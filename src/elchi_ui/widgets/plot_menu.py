from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QPushButton, QCheckBox, QButtonGroup, QVBoxLayout, QLabel, QFileDialog

DEFAULT_CONTROLS = ('Start', 'Clear', 'Export', 'Autoscale', 'Zoom')
CHECKABLE = {'Start', 'Autoscale', 'Zoom', 'Scale'}


class ElchPlotMenu(QWidget):
    """Plot controls and data source check boxes.

    sources: {objectName: label} or a list of names (label = name). The check boxes are in check_group;
             connect check_group.buttonToggled to ElchPlot.set_plot_visibility.
    controls: button names in display order. 'Start', 'Autoscale', 'Zoom' and 'Scale' are checkable;
              Autoscale starts checked. Connect Autoscale to ElchPlot.toggle_autoscale and Zoom to
              ElchPlot.toolbar.zoom.
    """
    start_toggled = Signal(bool)   # True: start, False: stop
    clear_requested = Signal()
    export_requested = Signal(str)  # file path

    def __init__(self, sources: dict[str, str] | list[str], controls=DEFAULT_CONTROLS,
                 export_default: str = 'Logs/Log.csv', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.export_default = export_default
        if not isinstance(sources, dict):
            sources = {name: name for name in sources}

        self.buttons = {key: QPushButton(parent=self, text=key, objectName=key) for key in controls}
        for key, button in self.buttons.items():
            button.setCheckable(key in CHECKABLE)
        if 'Autoscale' in self.buttons:
            self.buttons['Autoscale'].setChecked(True)

        self.checks = {key: QCheckBox(parent=self, text=label, objectName=key) for key, label in sources.items()}
        self.check_group = QButtonGroup()
        self.check_group.setExclusive(False)

        vbox = QVBoxLayout()
        vbox.addWidget(QLabel(text='Plotting', objectName='Header'))
        for button in self.buttons.values():
            vbox.addWidget(button)
        if 'Start' in self.buttons:
            self.buttons['Start'].clicked.connect(lambda: self.start_toggled.emit(self.buttons['Start'].isChecked()))
        if 'Clear' in self.buttons:
            self.buttons['Clear'].clicked.connect(self.clear_plot)
        if 'Export' in self.buttons:
            self.buttons['Export'].clicked.connect(self.export_data)

        vbox.addSpacing(20)
        vbox.addWidget(QLabel(text='Data sources', objectName='Header'))
        for button in self.checks.values():
            button.setChecked(True)
            self.check_group.addButton(button)
            vbox.addWidget(button)
        vbox.addStretch()
        vbox.setSpacing(10)
        vbox.setContentsMargins(10, 10, 10, 10)
        self.setLayout(vbox)

    def clear_plot(self):
        self.clear_requested.emit()
        if 'Start' in self.buttons and self.buttons['Start'].isChecked():
            self.buttons['Start'].click()

    def export_data(self):
        if (file_path := QFileDialog.getSaveFileName(self, 'Save as...', self.export_default, 'CSV (*.csv)')[0]) != '':
            self.export_requested.emit(file_path)
