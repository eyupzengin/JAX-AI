import subprocess
import os


PROGRAMS = {
    "chrome": [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ],

    "not defteri": [
        "notepad.exe"
    ],

    "hesap makinesi": [
        "calc.exe"
    ],

    "paint": [
        "mspaint.exe"
    ]
}


def open_program(program_name: str):

    if program_name not in PROGRAMS:
        return "Bu program desteklenmiyor."

    for path in PROGRAMS[program_name]:

        try:

            if path.endswith(".exe") and "\\" not in path:
                subprocess.Popen(path)
                return f"{program_name} açılıyor."

            if os.path.exists(path):
                subprocess.Popen(path)
                return f"{program_name} açılıyor."

        except Exception:
            pass

    return f"{program_name} bulunamadı."