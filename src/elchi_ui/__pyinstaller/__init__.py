from pathlib import Path


def get_hook_dirs():
    """Found by PyInstaller through the 'pyinstaller40' entry point, so apps need no .spec changes"""
    return [str(Path(__file__).parent)]
