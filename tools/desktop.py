import os
import subprocess
from pathlib import Path


def open_notepad() -> str:
    """Windows Not Defteri uygulamasını açar."""
    try:
        subprocess.Popen(["notepad.exe"])
        return "Not Defteri açıldı."
    except OSError as error:
        return f"Not Defteri açılamadı: {error}"


def open_calculator() -> str:
    """Windows Hesap Makinesi uygulamasını açar."""
    try:
        subprocess.Popen(["calc.exe"])
        return "Hesap Makinesi açıldı."
    except OSError as error:
        return f"Hesap Makinesi açılamadı: {error}"


def open_chrome() -> str:
    """Google Chrome tarayıcısını açar."""

    possible_paths = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(os.environ.get("LOCALAPPDATA", ""))
        / r"Google\Chrome\Application\chrome.exe",
    ]

    for chrome_path in possible_paths:
        if chrome_path.is_file():
            subprocess.Popen([str(chrome_path)])
            return "Google Chrome açıldı."

    return "Google Chrome bilgisayarda bulunamadı."


def open_vscode() -> str:
    """Visual Studio Code uygulamasını açar."""

    possible_paths = [
        Path(os.environ.get("LOCALAPPDATA", ""))
        / r"Programs\Microsoft VS Code\Code.exe",
        Path(r"C:\Program Files\Microsoft VS Code\Code.exe"),
        Path(r"C:\Program Files (x86)\Microsoft VS Code\Code.exe"),
    ]

    for vscode_path in possible_paths:
        if vscode_path.is_file():
            subprocess.Popen([str(vscode_path)])
            return "Visual Studio Code açıldı."

    # VS Code PATH değişkenine ekliyse bu yöntem çalışabilir.
    try:
        subprocess.Popen(["code"])
        return "Visual Studio Code açıldı."
    except OSError:
        return "Visual Studio Code bilgisayarda bulunamadı."