from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QToolButton, QHBoxLayout, QDialog, QLabel, QVBoxLayout, QPushButton, QTextBrowser


@dataclass
class AppInfo:
    """Shown in the About dialog of the title bar"""
    name: str
    version: str
    license: str
    author: str
    contact: str
    source: str


class ElchTitlebar(QWidget):
    """Title bar for frameless windows: drag to move, About / Minimize / Close buttons.

    app_info: contents of the About dialog.
    documents: buttons in the About dialog that show a markdown file, as {button text: path},
               e.g. {'View license info': Path('License/License.md'), 'View GPL3': Path('License/gpl-3.0.md')}
    """
    def __init__(self, app_info: AppInfo, documents: dict[str, Path] | None = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.app_info = app_info
        self.documents = documents or {}

        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setMinimumHeight(50)
        self.buttons = {key: QToolButton(self, objectName=key) for key in ['About', 'Minimize', 'Close']}

        hbox = QHBoxLayout()
        hbox.addStretch(1)
        hbox.addStretch(10)
        for button in self.buttons.values():
            button.setFixedSize(50, 50)
            hbox.addWidget(button)

        hbox.setContentsMargins(0, 0, 0, 0)
        hbox.setSpacing(0)
        self.setLayout(hbox)

        self.drag_position = None
        self.buttons['Minimize'].clicked.connect(self.minimize)
        self.buttons['Close'].clicked.connect(self.close)
        self.buttons['About'].clicked.connect(self.show_about)

    def mouseMoveEvent(self, event):
        # Enable mouse dragging
        if event.buttons() == Qt.LeftButton and self.drag_position is not None:
            self.window().move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()

    def mousePressEvent(self, event):
        # Enable mouse dragging
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.window().frameGeometry().topLeft()
            event.accept()

    def minimize(self):
        self.window().showMinimized()

    def close(self):
        self.window().close()

    def show_about(self):
        info = self.app_info
        dlg = QDialog(self)
        dlg.setWindowTitle('About')
        dlg.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)

        vbox = QVBoxLayout()
        vbox.setContentsMargins(20, 20, 20, 20)
        vbox.setSpacing(10)
        vbox.addWidget(QLabel(text=f'{info.name} {info.version}', objectName='Header'), alignment=Qt.AlignHCenter)

        license_label = QLabel(f'License: {info.license}')
        license_label.setOpenExternalLinks(True)
        vbox.addWidget(license_label, alignment=Qt.AlignHCenter)

        vbox.addWidget(QLabel(f'Maintainer: {info.author}'), alignment=Qt.AlignHCenter)
        vbox.addWidget(QLabel(f'Contact: {info.contact}'), alignment=Qt.AlignHCenter)

        source_label = QLabel(f'Source: {info.source}')
        source_label.setOpenExternalLinks(True)
        vbox.addWidget(source_label, alignment=Qt.AlignHCenter)

        for text, path in self.documents.items():
            vbox.addWidget(button := QPushButton(text))
            button.clicked.connect(lambda _=False, t=text, p=path: self.show_document(t, p))
        vbox.addWidget(button := QPushButton('Close'))
        button.clicked.connect(dlg.close)

        dlg.setLayout(vbox)
        dlg.exec()

    def show_document(self, title: str, path: Path):
        """Show a markdown file in a frameless, resizable dialog"""
        dlg = QDialog(self)
        dlg.setWindowTitle(title)
        dlg.setSizeGripEnabled(True)
        dlg.setMinimumSize(600, 400)
        dlg.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)

        text_browser = QTextBrowser()
        try:
            text_browser.setMarkdown(Path(path).read_text(encoding='utf-8'))
        except OSError as e:
            text_browser.setText(f'Error loading file: {e}')

        layout = QVBoxLayout()
        layout.addWidget(text_browser)
        layout.addWidget(close_button := QPushButton('Close'))
        close_button.clicked.connect(dlg.close)

        dlg.setLayout(layout)
        dlg.exec()
