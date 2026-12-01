"""Регистрация LightRead как приложения по умолчанию (Windows, HKCU)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

PROGID = "LightRead.Book"
_PREV = "LightReadPrev"


def extensions():
    from formats import ALL_EXTS
    return sorted(e.lower() for e in ALL_EXTS if e.startswith("."))


def command():
    """Команда для реестра:pythonw + main.py или готовый exe."""
    exe = Path(sys.executable)
    if getattr(sys, "frozen", False):
        return f'"{exe}" "%1"'
    gui = exe.with_name("pythonw.exe")
    if gui.exists():
        exe = gui
    script = Path(__file__).resolve().parent / "main.py"
    return f'"{exe}" "{script}" "%1"'


def _classes():
    import winreg
    return winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes")


def is_registered():
    if os.name != "nt":
        return False
    import winreg
    try:
        with _classes() as root:
            with winreg.OpenKey(root, ".fb2") as key:
                return winreg.QueryValueEx(key, "")[0] == PROGID
    except OSError:
        return False


def register():
    """Назначить LightRead обработчиком книг для текущего пользователя."""
    if os.name != "nt":
        return False
    import winreg
    root = _classes()
    try:
        for ext in extensions():
            with winreg.CreateKey(root, ext) as key:
                try:
                    old = winreg.QueryValueEx(key, "")[0]
                except OSError:
                    old = ""
                if old != PROGID:
                    winreg.SetValueEx(key, _PREV, 0, winreg.REG_SZ, str(old))
                winreg.SetValueEx(key, "", 0, winreg.REG_SZ, PROGID)
                # чтобы система предлагала LightRead в «Открыть с помощью»
                with winreg.CreateKey(key, "OpenWithProgids") as ow:
                    winreg.SetValueEx(ow, PROGID, 0, winreg.REG_SZ, "")
        with winreg.CreateKey(root, PROGID) as app:
            winreg.SetValueEx(app, "", 0, winreg.REG_SZ, "LightRead book")
            with winreg.CreateKey(app, "DefaultIcon") as icon:
                winreg.SetValueEx(icon, "", 0, winreg.REG_SZ, command().split('"')[1] + ",0")
            with winreg.CreateKey(app, r"shell\open\command") as cmd:
                winreg.SetValueEx(cmd, "", 0, winreg.REG_SZ, command())
        notify()
        return True
    finally:
        root.Close()


def unregister():
    """Вернуть прежние ассоциации, если они были сохранены."""
    if os.name != "nt":
        return False
    import winreg
    root = _classes()
    try:
        for ext in extensions():
            try:
                with winreg.CreateKey(root, ext) as key:
                    try:
                        old = winreg.QueryValueEx(key, _PREV)[0]
                    except OSError:
                        old = ""
                    winreg.SetValueEx(key, "", 0, winreg.REG_SZ, str(old))
                    winreg.DeleteValue(key, _PREV)
                    try:
                        with winreg.CreateKey(key, "OpenWithProgids") as ow:
                            winreg.DeleteValue(ow, PROGID)
                    except OSError:
                        pass
            except OSError:
                pass
        _delete_tree(root, PROGID)
        notify()
        return True
    finally:
        root.Close()


def _delete_tree(parent, path):
    import winreg
    try:
        with winreg.OpenKey(parent, path) as key:
            subs = []
            i = 0
            while True:
                try:
                    subs.append(winreg.EnumKey(key, i)); i += 1
                except OSError:
                    break
    except OSError:
        return
    for sub in subs:
        _delete_tree(parent, path + "\\" + sub)
    try:
        winreg.DeleteKey(parent, path)
    except OSError:
        pass


def notify():
    try:
        import ctypes
        # SHCNE_ASSOCCHANGED | SHCNF_IDLIST
        ctypes.windll.shell32.SHChangeNotify(0x08000000, 0x1000, None, None)
    except Exception:
        pass
