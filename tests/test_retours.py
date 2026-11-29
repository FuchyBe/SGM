# -*- coding: utf-8 -*-
"""Retours chiffrés (décision du 2026-11-29) : paquet anonymisé, chiffrement, envoi ntfy, secours hors ligne,
« Mes envois », relevé public (jamais déchiffré) et déchiffrement par le développeur."""
import importlib.util
import io
import json
import os
import tarfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtWidgets import QApplication  # noqa: E402

from helpers import ROOT, SandboxTest, m  # noqa: E402

APP = QApplication.instance() or QApplication([])


def keypair():
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    k = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    priv = k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                           serialization.NoEncryption())
    pub = k.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
    return priv, pub


PRIV, PUB = keypair()


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class FakeNtfy:
    """Faux relais ntfy : PUT /<topic> garde la pièce jointe ; GET /<topic>/json?poll=1 la liste ; GET /file/<n>."""

    def __init__(self, fail=False):
        self.msgs, self.fail = [], fail
        outer = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_PUT(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                if outer.fail:
                    self.send_response(503)
                    self.end_headers()
                    return
                n = len(outer.msgs)
                outer.msgs.append({"id": f"msg{n:06d}", "headers": dict(self.headers), "body": body,
                                   "path": self.path})
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"{}")

            def do_GET(self):
                if self.path.startswith("/file/"):
                    data = outer.msgs[int(self.path.rsplit("/", 1)[-1])]["body"]
                else:
                    since = self.path.split("since=", 1)[-1]
                    start = 0 if since == "all" else next(
                        (i + 1 for i, x in enumerate(outer.msgs) if x["id"] == since), 0)
                    lines = [json.dumps({"id": x["id"], "event": "message", "message": x["headers"]["Message"],
                                         "attachment": {"url": f"{outer.url}/file/{i}"}})
                             for i, x in enumerate(outer.msgs) if i >= start]
                    data = ("\n".join(lines) + "\n").encode()
                self.send_response(200)
                self.end_headers()
                self.wfile.write(data)

        self.httpd = HTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.httpd.server_port}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class FeedbackTest(SandboxTest):
    def setUp(self):
        super().setUp()
        (self.tmp / "home" / "Documents").mkdir(parents=True, exist_ok=True)
        os.environ["USERPROFILE"] = str(self.tmp / "home")
        self.srv = FakeNtfy()
        self.addCleanup(self.srv.close)

    def bundle(self, **kw):
        ref = m.new_feedback_ref("bug")
        data, env = m.build_feedback_bundle(ref, "bug", "MSFS 2024", "fr",
                                            {"what": r"Plante dans C:\Users\Jean Dupont\Downloads"}, "Plantage",
                                            **kw)
        return ref, data, env

    def test_reference(self):
        for kind in ("bug", "idea"):
            ref = m.new_feedback_ref(kind)
            self.assertTrue(m._REF_RE.fullmatch(ref))
            self.assertTrue(ref.startswith("SGM-BUG-" if kind == "bug" else "SGM-IDEA-"))

    def test_paquet_anonymise(self):
        m.LOG.info(r"chemin C:\Users\Jean Dupont\Documents\x")
        img = self.tmp / "capture.png"
        img.write_bytes(b"\x89PNG" + b"0" * 100)
        ref, data, env = self.bundle(include_log=True, include_settings=True, image=img, contact="Jean#1234",
                                     report={"schema": 1, "scenes": []})
        with tarfile.open(fileobj=io.BytesIO(data)) as t:
            names = t.getnames()
            self.assertEqual(names[0], "report.json")
            self.assertEqual(set(names), {"report.json", "message.md", "statics-report.json", "sgm.log",
                                          "settings.json", "image.png"})
            text = b"".join(t.extractfile(n).read() for n in names if n != "image.png").decode()
        self.assertNotIn("Jean Dupont", text)
        self.assertIn(r"~\Downloads", text)
        self.assertEqual(env["id"], ref)
        self.assertEqual(env["contact"], "Jean#1234")

    def test_image_trop_grosse_ou_mauvais_format(self):
        big = self.tmp / "big.png"
        big.write_bytes(b"0" * (m.FEEDBACK_IMAGE_MAX + 1))
        gif = self.tmp / "x.gif"
        gif.write_bytes(b"GIF")
        for f in (big, gif):
            with self.assertRaises(m.FeedbackError):
                self.bundle(image=f)

    def test_chiffrement_aller_retour(self):
        _ref, data, _env = self.bundle()
        blob = m.encrypt_feedback(data, PUB)
        self.assertTrue(blob.startswith(m.FEEDBACK_MAGIC))
        self.assertNotIn(b"Plantage", blob)
        self.assertEqual(m.decrypt_feedback(blob, PRIV), data)
        bad = bytearray(blob)
        bad[-1] ^= 1
        with self.assertRaises(Exception):                       # toute altération est détectée (AES-GCM)
            m.decrypt_feedback(bytes(bad), PRIV)

    def test_cle_publique_integree(self):
        blob = m.encrypt_feedback(b"test")                       # la clé de l'exe est une vraie clé RSA
        self.assertTrue(blob.startswith(m.FEEDBACK_MAGIC))
        self.assertNotIn(b"PRIVATE", m.FEEDBACK_PUBLIC_KEY)
        for f in ROOT.rglob("*.pem"):                            # aucune clé privée dans le dépôt
            self.assertNotIn(b"PRIVATE", f.read_bytes(), f)

    def test_envoi_seule_la_reference_en_clair(self):
        ref, data, _ = self.bundle()
        entry = m.send_feedback(ref, "bug", "Plantage", m.encrypt_feedback(data, PUB), server=self.srv.url)
        self.assertEqual(entry["status"], "sent")
        msg = self.srv.msgs[0]
        self.assertEqual(msg["path"], "/" + m.FEEDBACK_TOPIC)
        self.assertEqual(msg["headers"]["Message"], ref)
        self.assertEqual(msg["headers"]["Filename"], f"{ref}.sgmfb")
        self.assertNotIn("Plantage", json.dumps(msg["headers"]))
        self.assertEqual(m.decrypt_feedback(msg["body"], PRIV), data)
        self.assertEqual(m.feedback_history()[-1]["id"], ref)

    def test_hors_ligne_garde_le_fichier_puis_reessaie(self):
        ref, data, _ = self.bundle()
        blob = m.encrypt_feedback(data, PUB)
        self.srv.fail = True
        entry = m.send_feedback(ref, "bug", "Plantage", blob, server=self.srv.url)
        self.assertEqual(entry["status"], "saved")
        saved = Path(entry["saved"])
        self.assertEqual(saved, self.tmp / "home" / "Documents" / "SGM-retours" / f"{ref}.sgmfb")
        self.assertEqual(saved.read_bytes(), blob)
        self.srv.fail = False
        self.assertEqual(m.retry_feedback(ref, server=self.srv.url)["status"], "sent")
        self.assertEqual(m.feedback_history()[-1]["status"], "sent")
        self.assertEqual(self.srv.msgs[-1]["body"], blob)

    def test_jamais_de_reseau_dans_les_tests_sans_serveur(self):
        with self.assertRaises(m.FeedbackError):
            m.post_feedback("SGM-BUG-AAAA", "bug", b"x")         # SGM_NO_UPDATE : aucun envoi réel

    def test_releve_public_ne_dechiffre_pas_et_reprend(self):
        releve = load_script("retours_releve")
        refs = []
        for _ in range(2):
            ref, data, _ = self.bundle()
            m.send_feedback(ref, "bug", "x", m.encrypt_feedback(data, PUB), server=self.srv.url)
            refs.append(ref)
        out = self.tmp / "store"
        got = releve.collect(out, self.srv.url, m.FEEDBACK_TOPIC)
        self.assertEqual(sorted(got), sorted(f"{r}.sgmfb" for r in refs))
        self.assertEqual((out / ".state").read_text(), self.srv.msgs[-1]["id"])
        self.assertEqual(releve.collect(out, self.srv.url, m.FEEDBACK_TOPIC), [])    # rien de nouveau
        for f in out.glob("*.sgmfb"):
            self.assertTrue(f.read_bytes().startswith(m.FEEDBACK_MAGIC))     # toujours chiffré

    def test_dechiffrement_developpeur(self):
        dech = load_script("retours_dechiffrer")
        ref, data, _ = self.bundle(include_log=True)
        src = self.tmp / "chiffres"
        src.mkdir()
        (src / f"{ref}.sgmfb").write_bytes(m.encrypt_feedback(data, PUB))
        key = self.tmp / "k.pem"
        key.write_bytes(PRIV)
        out = self.tmp / "retours"
        self.assertEqual(dech.main(["--key", str(key), "--out", str(out), str(src)]), [ref])
        d = out / ref
        self.assertEqual(sorted(p.name for p in d.iterdir()),
                         ["message.md", "report.json", "report.md", "sgm.log"])
        self.assertIn("Plantage", (d / "report.md").read_text(encoding="utf-8"))

    def test_fenetre_envoi_chiffre_et_secours_github(self):
        d = m.ReportDialog("bug", "MSFS 2024")
        self.assertEqual(d.send.text(), m.tr("rd_send"))
        self.assertTrue(d.cb_settings.isChecked())
        d.inputs["what"].setPlainText("ça plante")
        d.inputs["contact"].setText("Jean")
        d.toggle_preview()
        self.assertIn("settings.json", d.preview.toPlainText())
        self.assertIn(m.tr("rd_preview_encrypted"), d.preview.toPlainText())
        d.accept_github()
        self.assertTrue(d.via_github)
        d.deleteLater()
        APP.processEvents()

    def test_open_report_envoie_par_le_fil(self):
        w = m.MainWindow()
        self.addCleanup(lambda: (w.close(), w.deleteLater(), APP.processEvents()))
        sent = []

        class FakeDlg:
            def __init__(self, *a, **k):
                self.kind, self.via_github, self.image_path = "idea", False, None
                self.summary = mock.Mock(text=lambda: "Idée")
                self.cb_report = self.cb_log = self.cb_settings = mock.Mock(isChecked=lambda: False)

            def exec(self):
                return m.QDialog.Accepted

            def fields(self):
                return {"idea": "Une idée"}

            def contact(self):
                return ""

            def deleteLater(self):
                pass

        with mock.patch.object(m, "ReportDialog", FakeDlg), \
                mock.patch.object(m, "send_feedback", lambda ref, kind, title, blob: sent.append((ref, kind, title))
                                  or {"id": ref, "status": "sent"}), \
                mock.patch.object(m.QMessageBox, "information") as info:
            w.open_report("idea")
            w.fb_worker.wait(5000)
            APP.processEvents()
        self.assertEqual(sent[0][1], "idea")
        self.assertTrue(m._REF_RE.fullmatch(sent[0][0]))
        self.assertIn(sent[0][0], info.call_args[0][2])

    def test_mes_envois(self):
        m._record({"id": "SGM-BUG-AAAA", "type": "bug", "title": "x", "ts": "t", "status": "saved", "saved": "z"})
        m._record({"id": "pas-une-ref", "type": "bug"})
        d = m.FeedbackHistoryDialog()
        self.assertEqual(d.list.count(), 1)
        d.list.setCurrentRow(0)
        self.assertTrue(d.retry_btn.isEnabled())
        d.deleteLater()
        APP.processEvents()

    def test_workflow_public_sans_cle(self):
        wf = (ROOT / ".github" / "workflows" / "retours-releve.yml").read_text(encoding="utf-8")
        self.assertIn("retours_releve.py", wf)
        self.assertNotIn("dechiffr", wf.lower().replace("déchiffr", ""))   # jamais de déchiffrement public
        self.assertNotIn("secrets.", wf)
        self.assertIn(m.FEEDBACK_TOPIC, (ROOT / "scripts" / "retours_releve.py").read_text(encoding="utf-8"))
