"""Loading of the shared Elchi resources: fonts, stylesheets, icons and the matplotlib style."""
from collections.abc import Iterable
from functools import cache
from pathlib import Path

RESOURCES = Path(__file__).resolve().parent / 'resources'
ICONS = RESOURCES / 'icons'
FONTS = RESOURCES / 'fonts'
QSS = RESOURCES / 'qss'
PLOT_STYLE = RESOURCES / 'plot_style.mplstyle'

FONT_REGULAR = FONTS / 'Roboto-Regular.ttf'
FONT_LIGHT = FONTS / 'Roboto-Light.ttf'


def icon_path(name: str) -> str:
    """Absolute path of an icon, e.g. icon_path('ElchiHead.png')"""
    path = ICONS / name
    if not path.is_file():
        raise FileNotFoundError(f'No Elchi icon named {name!r}')
    return str(path)


@cache
def register_qt_resources() -> None:
    """Register the Roboto fonts with Qt and the 'icons:' search path used by the stylesheets.

    Needs an existing QApplication.
    """
    from PySide6.QtCore import QDir
    from PySide6.QtGui import QFontDatabase

    QDir.addSearchPath('icons', str(ICONS))
    for font in (FONT_LIGHT, FONT_REGULAR):
        QFontDatabase.addApplicationFont(str(font))


def load_stylesheet(extra: Iterable[str | Path] = ()) -> str:
    """Return the base stylesheet, followed by any extra stylesheets.

    extra: names of bundled stylesheets (e.g. 'compat_elchiplex') or paths to an app's own .qss files.
    Later rules win, so app-specific files can override the base.
    """
    parts = [(QSS / 'base.qss').read_text(encoding='utf-8')]
    for item in extra:
        path = Path(item)
        if not path.suffix:
            path = QSS / f'{item}.qss'
        parts.append(path.read_text(encoding='utf-8'))
    return '\n\n'.join(parts)


def apply_theme(widget, extra: Iterable[str | Path] = ()) -> None:
    """Register fonts and icons and set the stylesheet on a widget or the QApplication"""
    register_qt_resources()
    widget.setStyleSheet(load_stylesheet(extra))


@cache
def use_plot_style() -> None:
    """Activate the Elchi matplotlib style and make the Roboto fonts known to matplotlib"""
    import matplotlib.style
    from matplotlib import font_manager

    for font in (FONT_LIGHT, FONT_REGULAR):
        font_manager.fontManager.addfont(str(font))
    matplotlib.style.use(str(PLOT_STYLE))
