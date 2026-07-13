import os
from pathlib import Path


USER_HOME = Path.home()

KNOWN_FOLDERS = {
    "masaüstü": USER_HOME / "Desktop",
    "desktop": USER_HOME / "Desktop",
    "belgeler": USER_HOME / "Documents",
    "documents": USER_HOME / "Documents",
    "indirilenler": USER_HOME / "Downloads",
    "downloads": USER_HOME / "Downloads",
}


def get_desktop_path() -> Path:
    """Kullanıcının masaüstü klasörünü döndürür."""
    desktop = USER_HOME / "Desktop"

    if desktop.exists():
        return desktop

    # OneDrive kullanan Windows sistemleri için
    onedrive_desktop = USER_HOME / "OneDrive" / "Desktop"

    if onedrive_desktop.exists():
        return onedrive_desktop

    return desktop


def create_desktop_folder(folder_name: str) -> str:
    """Masaüstünde güvenli şekilde yeni bir klasör oluşturur."""

    clean_name = folder_name.strip()

    if not clean_name:
        return "Klasör adı boş olamaz."

    if any(character in clean_name for character in r'<>:"/\|?*'):
        return "Klasör adında geçersiz karakterler var."

    folder_path = get_desktop_path() / clean_name

    if folder_path.exists():
        return f"{clean_name} adlı klasör zaten var."

    try:
        folder_path.mkdir(parents=False, exist_ok=False)
        return f"{clean_name} adlı klasör masaüstünde oluşturuldu."

    except OSError as error:
        return f"Klasör oluşturulamadı: {error}"


def create_desktop_file(file_name: str) -> str:
    """Masaüstünde boş bir dosya oluşturur."""

    clean_name = file_name.strip()

    if not clean_name:
        return "Dosya adı boş olamaz."

    if any(character in clean_name for character in r'<>:"/\|?*'):
        return "Dosya adında geçersiz karakterler var."

    file_path = get_desktop_path() / clean_name

    if file_path.exists():
        return f"{clean_name} adlı dosya zaten var."

    try:
        file_path.touch(exist_ok=False)
        return f"{clean_name} adlı dosya masaüstünde oluşturuldu."

    except OSError as error:
        return f"Dosya oluşturulamadı: {error}"


def open_known_folder(folder_name: str) -> str:
    """Bilinen bir Windows klasörünü açar."""

    normalized_name = folder_name.lower().strip()

    if normalized_name in {"masaüstü", "desktop"}:
        folder_path = get_desktop_path()
    else:
        folder_path = KNOWN_FOLDERS.get(normalized_name)

    if folder_path is None:
        return f"{folder_name} adlı klasör desteklenmiyor."

    if not folder_path.exists():
        return f"{folder_name} klasörü bulunamadı."

    try:
        os.startfile(folder_path)
        return f"{folder_name} klasörü açıldı."

    except OSError as error:
        return f"Klasör açılamadı: {error}"