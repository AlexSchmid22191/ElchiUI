from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtGui import QFontMetrics
from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout, QToolButton, QSizePolicy


class ElchNotificationBar(QWidget):
    """One-line message bar with history (up / down) and a clear button. Connect app signals to display_message."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setAttribute(Qt.WA_StyledBackground, True)

        self._messages = []
        self._current_index = -1

        self._label = QLabel('')
        self._label.setWordWrap(False)
        self._label.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self._label.setTextInteractionFlags(Qt.NoTextInteraction)
        self._label.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)

        self._btn_up = QToolButton(objectName='up')
        self._btn_down = QToolButton(objectName='down')
        self._btn_clear = QToolButton(objectName='clear')

        self._btn_up.clicked.connect(self.show_previous)
        self._btn_down.clicked.connect(self.show_next)
        self._btn_clear.clicked.connect(self.clear_history)

        layout = QHBoxLayout()
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(4)
        layout.addWidget(self._btn_up)
        layout.addWidget(self._btn_down)
        layout.addWidget(self._label, 1)
        layout.addWidget(self._btn_clear)

        self.setLayout(layout)

    def display_message(self, text: str):
        text = f'{datetime.now().strftime("%Y-%m-%dT%H:%M:%S%z")} - {text}'
        self._messages.append(text)
        self._current_index = len(self._messages) - 1
        self._show_current()

    def _show_current(self):
        if 0 <= self._current_index < len(self._messages):
            text = self._messages[self._current_index]
            metrics = QFontMetrics(self._label.font())
            self._label.setText(metrics.elidedText(text, Qt.ElideRight, max(0, self._label.width())))
            self._label.setToolTip(text)
        else:
            self._label.setText('')
            self._label.setToolTip('')

    def show_previous(self):
        if self._messages:
            self._current_index = max(0, self._current_index - 1)
            self._show_current()

    def show_next(self):
        if self._messages:
            self._current_index = min(len(self._messages) - 1, self._current_index + 1)
            self._show_current()

    def clear_history(self):
        self._messages.clear()
        self._current_index = -1
        self._label.clear()
