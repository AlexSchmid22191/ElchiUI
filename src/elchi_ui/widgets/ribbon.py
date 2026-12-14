from collections.abc import Iterable

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QWidget, QPushButton, QButtonGroup, QLabel, QVBoxLayout

from elchi_ui.theme import icon_path


class ElchRibbon(QWidget):
    """Vertical menu bar on the left: logo, one checkable button per menu and an optional shutdown button.

    menus: menu names; each button's objectName is the menu name, so the stylesheet picks its icon
           (ElchRibbon QPushButton#<name>).
    logo: path of the logo image, defaults to the ElchiTools head.
    """
    shutdown_requested = Signal()

    def __init__(self, menus: Iterable[str], logo: str | None = None, shutdown_button: bool = True,
                 *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setAttribute(Qt.WA_StyledBackground, True)
        self.menus = list(menus)
        self.menu_buttons = {key: QPushButton(parent=self, objectName=key) for key in self.menus}
        self.buttongroup = QButtonGroup()
        elchi_icon = QLabel()
        elchi_icon.setPixmap(QPixmap(logo or icon_path('ElchiHead.png')))

        vbox = QVBoxLayout()
        vbox.addWidget(elchi_icon, alignment=Qt.AlignHCenter)
        for button in self.menu_buttons.values():
            vbox.addWidget(button)
            self.buttongroup.addButton(button)
            button.setCheckable(True)
            button.setFixedSize(150, 100)

        vbox.addStretch()

        self.kill_button = None
        if shutdown_button:
            self.kill_button = QPushButton(parent=self, objectName='Shutdown')
            self.kill_button.setFixedSize(150, 100)
            self.kill_button.clicked.connect(self.shutdown_requested.emit)
            vbox.addWidget(self.kill_button)

        vbox.setContentsMargins(0, 0, 0, 0)
        vbox.setSpacing(0)
        self.setMinimumWidth(150)
        self.setLayout(vbox)
