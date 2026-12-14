from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QStackedLayout


class ElchMenu(QWidget):
    """Right-hand menu panel showing one of several sub menus at a time.

    menus: {name: widget}; the names match the ribbon buttons. Connect
    ribbon.buttongroup.buttonToggled to adjust_visibility.
    """
    def __init__(self, menus: dict[str, QWidget], width: int = 260, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setFixedWidth(width)
        self.setAttribute(Qt.WA_StyledBackground, True)

        self.menus = menus

        self.stacked = QStackedLayout()
        self.stacked.setSpacing(0)
        self.stacked.setContentsMargins(0, 0, 0, 0)

        for widget in self.menus.values():
            widget.setParent(self)
            self.stacked.addWidget(widget)

        self.setLayout(self.stacked)

    def adjust_visibility(self, button, visibility=True):
        self.stacked.setCurrentWidget(self.menus[button.objectName()])
