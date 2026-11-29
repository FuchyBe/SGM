# SGM — Statics & GSX Manager · v1.0

<p align="center"><img src="assets/SGM-256.png" width="128" alt="SGM"></p>

**Static aircraft and GSX profiles manager for Microsoft Flight Simulator 2024 and 2020**
by **Fabian Fuchs** · freeware · portable · 12 languages

*Version française : [README_FR.md](README_FR.md)*

---

## What it does

Many sceneries ship **static aircraft** parked on the stands. They look nice, but they take the parking spots that AI traffic could use. Developers often provide an optional file to turn them off, but you have to find it and rename it by hand, scenery by scenery.

SGM does it for you:

- **Detects** every scenery that contains static aircraft files, in your Community folders and in any folder you add.
- **Switches** statics ON or OFF per scenery, or for all displayed sceneries at once.
- **Detects the GSX profiles** delivered inside sceneries and copies them into GSX in one click, including sceneries that ship several versions (e.g. FULL / LITE).
- **Shows which airports have no GSX profile yet**, detects profiles you installed manually, and searches flightsim.to for the missing ones in one click.
- **Installs downloaded GSX profiles**: drop the archive on the window, or let SGM find it in your Downloads folder.
- **Flags new sceneries** installed since the last launch.

## Requirements

- Windows 10 or 11 (64-bit)
- Microsoft Flight Simulator 2024 and/or 2020 (Microsoft Store or Steam)
- GSX Pro (optional, only for the GSX profile features)

## Installation

Two versions, same program: choose one.

**Installed version** (recommended): run `SGM_Setup_vX.Y.exe`. SGM is installed for your Windows account only (no administrator rights, in `%LOCALAPPDATA%\Programs\SGM`), with a Start menu shortcut and an uninstaller in *Settings › Apps › Installed apps*. Settings and backups are stored in `%APPDATA%\SGM`. If you used the portable version, SGM offers at the first launch to **import its data** (settings, statics profiles, backups, original states): choose its folder; the portable copy is left untouched (also in *Settings › Import from the portable version…*). Uninstalling keeps your data unless you ask to delete it.

**Portable version**: nothing to install.

1. Unzip `SGM_v1.0.zip` anywhere (tools folder, USB stick…).
2. Run `SGM.exe` from the `SGM` folder.

Keep the whole `SGM` folder together: `SGM.exe` needs the `_internal` folder next to it.

On first launch SGM creates a `SGM_data` folder next to `SGM.exe`, containing its settings and backups. If you move SGM, move the whole folder. If SGM sits in a write-protected folder (such as `Program Files`), the data is stored in `%APPDATA%\SGM` instead.

**Uninstall:** installed version: *Installed apps › SGM › Uninstall*; portable version: delete the `SGM` folder. Changes already made to your sceneries stay as they are, so switch them back first if needed.

## Quick start

1. **Close the simulator.**
2. Start SGM. Your Community folders are found automatically and scanned.
3. Use the switch on each row to turn the statics ON or OFF, or filter the list and use **All OFF** / **All ON** in the Statics column header (simple cases only: sceneries to check are never switched in bulk).
4. In the **GSX profile** column, click **Copy to GSX** or choose the version to activate.
5. Start the simulator.

The full user guide is in the app: **Help › User guide** (F1).

## Features

### Static aircraft
- **Statics profiles** (toolbar, or Tools › Statics profiles): save the ON/OFF state of your sceneries under a name and apply it later in one click; only the sceneries that differ are switched, sceneries to check are never touched, and applying a profile can be undone.
- Files are detected when their name contains `static`, `statics` or `parked`, at any depth inside the scenery. Model libraries (`modelLib…`) and terrain flattens are ignored.
- The methods used by developers are recognised (based on a real library of more than 2,000 packages):
  - **Renaming**: `xxx_statics.bgl` (ON) ↔ `xxx_statics.bgl.off`, `xxx_statics.off` or `.disabled` (OFF) — iniBuilds, Drzewiecki Design, Orbx, JetStream, UK2000, Burning Blue… SGM keeps the developer's own naming.
  - **Variants**: `statics_on.bgl` + `statics_off.bgl` next to an active `statics.bgl`. The chosen variant is copied onto `statics.bgl`. Also `xxx-airport-statics` / `xxx-airport-nostatics` next to the active `xxx-airport.bgl` (Homa Sim).
  - **No-statics version**: `xxx.bgl` + `xxx.bgl.nostatic` (Orbx, Drzewiecki, UK2000). The developer's official method, the same as the Orbx Central control panel: OFF renames `xxx.bgl` → `xxx.bgl.static` and `xxx.bgl.nostatic` → `xxx.bgl`, and swaps `layout.json` with `layout.json.nostatic` when present; ON does the reverse. A `xxx.bgl.nostatic` on its own (Drzewiecki `XXXX_PLC.bgl.nostatic`) is simply renamed to `.bgl`.
  - **With-statics version**: `xxx.bgl` (no statics) + `xxx.bgl.staticq` (UK2000). ON saves `xxx.bgl` as `xxx.bgl.bak` and copies `xxx.bgl.staticq` onto `xxx.bgl`; OFF puts the original back.
  - **`.bgl.disabled`** (iniBuilds): ON copies it to `.bgl` (the `.disabled` file stays), OFF deletes the copy.
  - **With / without pair**: `xxx_static` + `xxx_nostatic` (iniBuilds), or a complete airport file `xxx-statics` that replaces `xxx`. Only one of the two is ever active, so the airport is never loaded twice.
- The package `layout.json` (and `total_package_size` in `manifest.json`) is updated automatically, like MSFSLayoutGenerator does. Without this, the simulator would ignore the change.
- Ambiguous cases are never changed automatically. They are shown in orange as **To check**.

### GSX profiles
- Profiles (`.ini` plus the matching `.py`) are detected anywhere inside the scenery. Readme and other files are ignored.
- **One profile**: Copy to GSX / ✓ Installed / Update.
- **Several versions**: one button per version. Green means active, red means not active, orange means the installed version cannot be identified. Activating a version removes the files of the other version from GSX. Your choice is remembered.
- A file is only removed from GSX if it is identical to the scenery's copy. A profile you edited by hand is never deleted.
- **Airports without a profile in the scenery**: SGM looks for a profile matching the ICAO code in the GSX folder.
  - **✓ Installed manually** means a profile you installed yourself was found.
  - The **flightsim.to ↗** button opens a web search for "ICAO GSX" limited to flightsim.to.
  - If another profile for the same airport is also installed, an orange warning is shown, because GSX could load the wrong one.
- The GSX destination folder is detected automatically and can be changed in **Folders**.

### Installing a downloaded GSX profile
- **Drop** the archive (`.zip`, `.7z`, `.rar`) or the `.ini`/`.py` files onto the SGM window, or click **Install GSX profile…**.
- SGM extracts only the profile files (`.ini` and matching `.py`), asks which version to install if there are several, shows the matching scenery and asks for confirmation before copying.
- At launch, SGM checks your **download folders** for recent archives containing a GSX profile and offers to install them, once per archive (can be turned off in **Settings**). **Scan** checks them again every time, skipping archives whose profiles are already in GSX.
- Download folders are set in **Folders**: Windows **Downloads** by default; change it or add others.
- After installing from Downloads, SGM can remove the archive (**Settings › After installing from Downloads**: Ask / Delete automatically / Never). Archives go to the Recycle Bin; an archive with an installation problem is never deleted (alert), nor any archive outside the Downloads folder.
- Archives are extracted safely: nothing is written outside a temporary folder, other files are ignored.
- `.zip` works out of the box. `.7z` and `.rar` need **7-Zip** (7-zip.org).

### Folders and simulators
- Automatic detection of the Community folders from `UserCfg.opt`, Microsoft Store or Steam. For MSFS 2024, both `Community` and `Community2024` are scanned.
- Airport sceneries are listed even without statics or GSX profile (ICAO code detected from the title). Aircraft and liveries are ignored.
- Manual folders, searched up to 8 levels deep (for example *Sceneries › Europe › Belgium › scenery*).
- **MSFS 2024 / MSFS 2020 mode** (Settings › Simulator). Each simulator keeps its own folders, GSX settings and choices.

### Interface
- 12 languages: English, Français, Deutsch, Español, Italiano, Português, Nederlands, Polski, Русский, 中文, 日本語, العربية (right-to-left).
- Search (name, ICAO, developer), **New sceneries** button, and one **filter per column** in the column headers, with the same logic: Statics (All, ON, OFF, To check, No statics) and GSX profile (All, Installed, To install, Installed manually, No profile, To check).
- The Statics and GSX columns fit their text automatically (one line), leaving all the remaining space to the scenery names. Drag the lines between the headers to set them yourself (setting remembered); double-click a line to go back to the automatic fit.
- Tooltips with the details of each file.
- Folder icon on each row to open the scenery folder.
- **Menus and shortcuts**: *Settings* (language, simulator, folders, downloads, updates), *Tools* (scan, install a GSX profile, statics profiles, undo, restore everything, analysis report, backups and log folders) and *Help*. Ctrl+F search, Esc clears the search then the filters, F5 scan, Ctrl+Z undo, F1 guide.

## Backups

**Undo** (button to the right of *Statics profiles*, or **Ctrl+Z**) cancels the last action — a switch, All ON / All OFF as a whole, a GSX profile copied or installed, a restore — and can be pressed again to go further back (10 actions kept). Files go back exactly as they were; if one was changed since, nothing is modified.

Before every change, the modified files are copied to `SGM_data\backups`:
- one folder per scenery, keeping the 10 most recent backups;
- GSX files in `backups\_GSX`.

**Tools › Open backups folder** opens it.

### Restore the original state

Before its very first change to a scenery, SGM records how it was in `SGM_data\origin` (statics files, `layout.json`, `manifest.json`). This record is never deleted by later backups. SGM also records every GSX profile it replaced, removed or added.

- **Right-click a scenery › Restore original state…** puts that scenery and its GSX profiles back as they were before SGM.
- **Tools › Restore everything to original…** does it for every scenery and the GSX folder, for example before removing SGM.
- Restoring is all or nothing: if a file no longer matches (edited by hand), nothing is changed and the files to check are listed.
- If the developer has updated the scenery since, its files are already original: nothing is done.

## Updates of SGM

At the first launch, SGM asks whether it may check for a new version. If you agree, once a day at most it asks GitHub (github.com/FuchyBe/SGM) for the latest version number. SGM only connects to GitHub: the version number and, if you choose **Update now**, the download of the new version; nothing else is sent. When a new version exists, **Update now** downloads it, checks its published SHA-256 fingerprint, closes SGM, replaces its files and restarts — `SGM_data` (settings, backups, profiles) is never touched, and the previous version is put back if something goes wrong. **Help › Check for updates…** checks at any time; **Settings › Check for updates at launch** turns it on or off.

## Updates of sceneries

A scenery update (for example through the Marketplace or an installer) may restore its original files. Just switch it again in SGM.

## Building from source

Requirements: Python 3.10 or newer.

1. Put `statics_manager.py`, `i18n.py`, `build_exe.bat`, both README files and the `licenses` folder together.
2. Run `build_exe.bat`. It installs PySide6 and PyInstaller, builds `dist\SGM\SGM.exe`, copies the licences and README files, and creates `dist\SGM_v1.0.zip`.

To run without building: `pip install pyside6`, then `python statics_manager.py`.

## Report a problem or suggest an idea

Use **Help › Report a problem…** or **Help › Suggest an idea…** in SGM. A small window asks for a title, what happened (or your idea), the scenery concerned and the message shown by SGM, and optionally a nickname or contact if you want an answer. Boxes add a statics analysis report, the SGM log and the SGM settings (ticked for a problem); you can add a screenshot (PNG or JPG, 4 MB at most). **Show what will be shared** displays the exact text and files.

**Send**: everything is **encrypted on your PC** with the developer's public key, then sent through the ntfy.sh relay, which only sees the encrypted file and a reference. No GitHub account is needed and only the developer can read it. SGM gives you a **reference** (e.g. `SGM-BUG-7K2M`): keep it if you talk about it on Discord or flightsim.to. **Help › My reports…** lists what was sent from this PC. Without Internet, the encrypted file is kept in `Documents\SGM-retours`: **Try again** later, or send the file another way. This is SGM's only connection besides the optional update check, and it happens only when you click **Send**.

If you prefer a public page, **or open a public GitHub issue** works as before: SGM prepares a `.zip` in `SGM_data\reports` and opens the public issue tracker (https://github.com/FuchyBe/SGM/issues, free GitHub account required) with your text filled in; nothing is sent before you click **Submit** there.

The SGM version, the simulator and the Windows version are added automatically. No personal information is sent: please do not paste your e-mail address or full file paths containing your user name.

### Statics analysis report

**Tools › Create a statics analysis report…** scans all your sceneries without changing anything and saves a `.json` file in `SGM_data\reports`. It lists the statics-like files found in each scenery (names inside the scenery, sizes, fingerprints, whether they are in `layout.json`, and how SGM understood them). It contains no personal path or user name. Attach it to a GitHub issue to help improve SGM's detection rules.

### Log

SGM keeps a log of what it does (launch, scans, every switch with the files renamed or copied, GSX installs, errors) in `SGM_data\logs\sgm.log`. Your user folder is replaced by `~`, so it contains no user name. It is limited to 5 files of 1 MB. **Tools › Open log folder** opens it.


## Support the project

SGM is free. If it saves you time, you can support its development:
**[paypal.me/Fuchy](https://paypal.me/Fuchy)** (also available in the app: Help › Support the project, or the ♥ icon).

## Licences and credits

- **SGM** © 2026 Fabian Fuchs. Freeware: free to use and to redistribute unmodified, free of charge. Selling it is not allowed. See `licenses/LICENSE-SGM.txt`.
- **Qt for Python (PySide6, Shiboken6) and Qt** © The Qt Company Ltd. and contributors. Used unmodified under the **GNU Lesser General Public License v3** (`licenses/LGPL-3.0-only.txt`, which refers to `licenses/GPL-3.0-only.txt`).
  - These libraries are separate files in the `_internal` folder and can be replaced by a compatible version.
  - Source code: https://code.qt.io/cgit/pyside/pyside-setup.git/ and https://download.qt.io/official_releases/
- **Python** © Python Software Foundation, PSF License (`licenses/Python-PSF-LICENSE.txt`).
- Built with **PyInstaller**. Its bootloader is GPL-2.0 with an exception allowing distribution under any licence.

Details and exact versions: `licenses/THIRD-PARTY-NOTICES.txt` and **Help › Licences** in the app.

## Disclaimer

**SGM is free software provided "as is", without warranty of any kind**, express or implied, including fitness for a particular purpose. You use it at your own risk.

- The application **renames, copies and deletes files** inside your add-on packages and in the GSX profiles folder, and rewrites their `layout.json` / `manifest.json`. Backups are made before every change, but you should keep your own backup of important add-ons.
- The author cannot be held liable for any damage, data loss, or malfunction of the simulator, add-ons or GSX resulting from the use of this application.
- Scenery and profile files remain the property of their respective developers. Respect their licence (EULA): this tool only switches options the developer already provides.
- A scenery or GSX update may overwrite the changes made by this application.
- This project is **independent**. It is not affiliated with, endorsed or supported by Microsoft, Asobo Studio, FSDreamTeam / Virtuali, or any scenery developer.
- Microsoft Flight Simulator is a trademark of Microsoft Corporation. GSX is a product of FSDreamTeam / Virtuali. All other names and trademarks are the property of their respective owners.

## Version history

**v1.0**
- **First stable version.** SGM leaves beta.
- **Installed version**: `SGM_Setup_v1.0.exe` installs SGM for your Windows account only (no administrator rights), with a Start menu shortcut and an uninstaller. The portable `.zip` stays available.
- **Import from the portable version**: at the first launch, the installed version offers to copy the data of your portable SGM (settings, statics profiles, backups, original states). The portable copy is left untouched.
- Uninstalling keeps your data unless you ask to delete it. Automatic updates work for both versions.

**beta v0.9.3**
- **Menus reorganised**: *Settings*, a new *Tools* menu (scan, install a GSX profile, statics profiles, undo, restore everything, analysis report, backups and log folders) and *Help*.
- **Keyboard shortcuts**: Ctrl+F search, Esc clears the search then the filters, F5 scan, Ctrl+Z undo, F1 guide.
- Clearer labels (*Statics profiles*, *New sceneries*), update question shown in a banner instead of a blocking window, lighter GSX column, Folders window in titled sections.

**beta v0.9.2**
- **Safety**: archives containing absolute or network paths are refused; .7z / .rar archives with an oversized profile file are refused before extraction; the updater only replaces SGM's own files and handles any folder name.
- **Reliability**: Undo and Restore are now all-or-nothing — if a file is locked midway (antivirus…), everything goes back as it was; the original state is kept after a restore (so Undo can find it again); a scenery moved or changed since the last scan is never touched; installing a GSX profile is blocked while the simulator runs.
- **Interface**: column header always visible while scrolling, better contrast for secondary text, clearer check boxes, file names readable in Arabic, compact ON/OFF buttons on narrow windows.
- **Translations** reviewed (Portuguese, Chinese, Arabic, Dutch, Japanese, Polish…) and guide updated.

**beta v0.9.1**
- **Fix**: *Help › Check for updates…* showed "HTTP Error 404" while no version was published yet on GitHub; it now says SGM is up to date.

**beta v0.9**
- **Automatic updates** (optional, asked at first launch): SGM checks GitHub once a day at most, shows what's new, downloads, verifies the SHA-256 fingerprint and restarts; `SGM_data` is kept and the previous version is put back if something goes wrong. Help › Check for updates… at any time.
- **Safety**: "Restore everything" never removes or overwrites a GSX profile you modified after SGM installed it; archives go to the Recycle Bin only from a fixed drive (kept on USB sticks / network drives instead of being deleted for good); file changes are blocked while MSFS 2020 **or** MSFS 2024 is running, and SGM asks if it cannot tell.
- **Safety**: backups stored per scenery package with their folder structure (no more overwritten copies); archives checked (number and size of files) before anything is extracted; Undo no longer keeps copies of files that were only renamed, and its copies are capped at 500 MB.
- **.7z / .rar archives** now tested with a real 7-Zip; `7zz` / `7za` recognised.
- **French interface complete**; stricter reading of MSFS's `UserCfg.opt`; resizable Folders and Guide windows.
- SGM can now be embedded in **3AM** (Again, Another Addon Manager) without any change for SGM on its own.

**beta v0.8**
- **Undo** (button or Ctrl+Z, 10 actions kept): a switch, All ON/OFF, a GSX profile, a restore — files back exactly as before, refused if a file changed since.
- **Statics profiles**: save the ON/OFF state of your sceneries under a name ("Dense AI traffic", "Photo flights") and apply it in one click (simple cases only, undoable).
- **Columns fit their text** (one line), scenery names get the rest; manual setting remembered, double-click to go back to automatic.
- **All OFF / All ON** moved to the Statics column header; simple cases only, sceneries to check are left untouched.
- **Scan also checks your download folders** for GSX profile archives; download folders can be changed or added in **Folders**.
- **Report a problem / Suggest an idea window**: your text goes straight into the GitHub page, report and log in one `.zip`, exact preview of what is shared.
- **Log** (`SGM_data\logs`, no user name), attached to bug reports; Help › Open log folder.
- **flightsim.to button**: web search limited to flightsim.to (the site's own search ignored the ICAO from a link); the search setting is removed.

**beta v0.7**
- **Statics: many more developer methods recognised**, built from a real library of more than 2,000 packages and the developers' own instructions: `.off`, `.disabled`, "static" singular and "parked" files, identical twin files, `.nostatic` versions (official Orbx / Drzewiecki method, compatible with the Orbx Central control panel, including the `layout.json` swap), `_static` / `_nostatic` pairs, complete airport files with statics, UK2000 `.staticq`. SGM keeps each developer's own naming.
- **Safety**: an airport is never loaded twice; unclear cases are never switched ("To check" + folder icon to do it manually); a `.bgl` missing from `layout.json` is never touched; model libraries and terrain flattens are ignored.
- **Fix**: SGM ≤ v0.6 could disable a complete airport file named `…-airport-statics.bgl` (Homa Sim), leaving the scenery without an airport. SGM now shows "No version active" and re-enables only one version.
- **Restore original state**: right-click a scenery › Restore original state…, or Help › Restore everything to original. SGM records each scenery and GSX profile as it was before its first change; restoring is all or nothing.
- **New icon** (application, window and taskbar).
- **GSX archives**: after installing from the Downloads folder, ask / delete automatically / never delete the archive (Recycle Bin); never on error.
- **Interface**: one filter per column (Statics and GSX, same logic), wider Statics and GSX columns that follow the window size and can be resized by hand.
- **Statics analysis report** (Help menu): read-only scan, no personal data, to help improve the detection rules. Help › Report a problem offers to create it and attach it.

**beta v0.6**
- Airport sceneries are listed even without statics or GSX profile (ICAO code detection).
- Detection of GSX profiles installed manually, and warning when two profiles exist for the same airport.
- One-click flightsim.to search for missing profiles ("ICAO GSX"), with a choice of search mode.
- Category filter: with statics, GSX profile in scenery, installed manually, no GSX profile.
- Install GSX profiles from downloaded archives: drag & drop, Install button, Downloads folder detection at launch (.zip; .7z/.rar with 7-Zip).
- Aircraft and liveries are skipped during the scan (faster).
- Help › Report a problem / Suggest an idea (pre-filled GitHub issue).

**beta v0.5**
- First public beta.
- Static aircraft: renaming and variant methods, automatic `layout.json` update.
- GSX profiles: detection, copy, multi-version management with remembered choice.
- MSFS 2024 (Community + Community2024) and MSFS 2020 modes with separate memory.
- Portable app, backups, 12 interface languages, user guide, licences.

---

SGM — Statics & GSX Manager © 2026 Fabian Fuchs · distributed free of charge.
