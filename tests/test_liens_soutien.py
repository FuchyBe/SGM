# -*- coding: utf-8 -*-
"""Liens de soutien (2026-12-06) : Ko-fi pour les dons, Discord « Cross-Tell Sim Companion » pour l'aide."""
import os
import re

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from unittest import mock  # noqa: E402

from PySide6.QtWidgets import QApplication, QMessageBox, QToolButton  # noqa: E402

from helpers import ROOT, SandboxTest, m  # noqa: E402

APP = QApplication.instance() or QApplication([])
KOFI, DISCORD = "https://ko-fi.com/fabianfuchs", "https://discord.gg/DM8kzF3gJE"


class LiensSoutienTest(SandboxTest):
    def window(self):
        w = m.MainWindow()
        self.addCleanup(lambda: (w.close(), w.deleteLater(), APP.processEvents()))
        return w

    def test_liens(self):
        self.assertEqual(m.DONATE_URL, KOFI)
        self.assertEqual(m.DISCORD_URL, DISCORD)

    def test_menu_aide_et_coin(self):
        w = self.window()
        keys = [a.data() for a in w.help_menu.actions() if a.data()]
        self.assertLess(keys.index("m_donate"), keys.index("m_discord"))
        tips = [b.toolTip() for b in w._corner.findChildren(QToolButton)]
        self.assertIn(m.tr("donate_tip"), tips)
        self.assertIn(m.tr("discord_tip"), tips)
        opened = []
        with mock.patch.object(m.QDesktopServices, "openUrl", lambda u: opened.append(u.toString())):
            w.donate()
            w.open_discord()
        self.assertEqual(opened, [KOFI, DISCORD])

    def test_a_propos(self):
        w = self.window()
        seen = {}
        with mock.patch.object(QMessageBox, "exec", lambda box: seen.setdefault("t", box.text())):
            w.about()
        self.assertIn(KOFI, seen["t"])
        self.assertIn(DISCORD, seen["t"])

    def test_textes_dans_toutes_les_langues(self):
        for lang in [c for c, _ in m.LANGS]:
            m.set_lang(lang)
            self.assertIn("Ko-fi", m.tr("m_donate"))
            self.assertIn("Discord", m.tr("m_discord"))
        m.set_lang("en")
        self.assertEqual(m.tr("m_donate"), "Support the project (Ko-fi)")
        self.assertEqual(m.tr("m_discord"), "Join the Discord (support, bugs, ideas)")

    def test_plus_de_paypal_hors_historique(self):
        for f in ("statics_manager.py", "i18n.py", "README.md", "README_FR.md", "licenses/LICENSE-SGM.txt"):
            self.assertNotRegex((ROOT / f).read_text(encoding="utf-8").lower(), r"paypal\.(me|com)", f)
        for f in ("README.md", "README_FR.md", "licenses/LICENSE-SGM.txt"):
            self.assertIn("discord.gg/DM8kzF3gJE", (ROOT / f).read_text(encoding="utf-8"), f)
