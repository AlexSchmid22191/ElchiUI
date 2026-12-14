import matplotlib.font_manager as fm
import matplotlib.ticker
import numpy as np
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure

from elchi_ui.theme import FONT_LIGHT, FONT_REGULAR, use_plot_style


def label_font(size: float = 14) -> fm.FontProperties:
    return fm.FontProperties(fname=FONT_REGULAR, size=size)


def tick_font(size: float = 11) -> fm.FontProperties:
    return fm.FontProperties(fname=FONT_LIGHT, size=size)


class ElchPlot(FigureCanvasQTAgg):
    """Live data plot in the Elchi style, with zoom (via a hidden matplotlib toolbar) and autoscale.

    lines: {key: (color, axis)} with axis 'left' or 'right'; a right axis (twinx) is only created if used.
    Subclasses connect their data source to add_data_point.
    """
    def __init__(self, lines: dict[str, tuple[str, str]], xlabel: str = 'Time (s)', ylabel: str = '',
                 right_ylabel: str = '', figsize: tuple[float, float] = (8, 6)):
        use_plot_style()
        super().__init__(Figure(figsize=figsize))

        self.ax = self.figure.subplots()
        self.ax_right = self.ax.twinx() if any(axis == 'right' for _, axis in lines.values()) else None

        # Hidden toolbar, only used to provide the zoom tool
        self.toolbar = NavigationToolbar2QT(self, self)
        self.toolbar.hide()

        self.ax.set_xlabel(xlabel, fontproperties=label_font())
        self.ax.set_ylabel(ylabel, fontproperties=label_font())
        if self.ax_right is not None:
            self.ax_right.set_ylabel(right_ylabel, fontproperties=label_font())

        for axis in self.all_axes:
            self._style_ticks(axis)

        self.axes_of = {key: self.ax_right if axis == 'right' else self.ax for key, (_, axis) in lines.items()}
        self.plots = {key: self.axes_of[key].plot([], color=color, marker='')[0] for key, (color, _) in lines.items()}

        self.autoscale = True
        self.figure.tight_layout()

    @property
    def all_axes(self):
        return [self.ax] if self.ax_right is None else [self.ax, self.ax_right]

    def _style_ticks(self, axis):
        ticks = [str(x) for x in range(11)]
        axis.set_yticks(range(11))
        axis.set_yticklabels(ticks, fontproperties=tick_font())
        axis.yaxis.set_major_locator(matplotlib.ticker.AutoLocator())
        axis.yaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter())
        if axis is self.ax:
            axis.set_xticks(range(11))
            axis.set_xticklabels(ticks, fontproperties=tick_font())
            axis.xaxis.set_major_locator(matplotlib.ticker.AutoLocator())
            axis.xaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter())

    def set_ylabel(self, text: str, right: bool = False):
        (self.ax_right if right else self.ax).set_ylabel(text, fontproperties=label_font())
        self.redraw()

    def add_data_point(self, values: dict, time: float):
        """Append one point per line: values = {key: y}"""
        for key, value in values.items():
            line = self.plots[key]
            line.set_data(np.append(line.get_xdata(), time), np.append(line.get_ydata(), value))
        if self.autoscale:
            self.rescale()
        self.redraw()

    def rescale(self):
        for axis in self.all_axes:
            axis.relim(visible_only=True)
            axis.autoscale()

    def redraw(self):
        self.figure.canvas.draw()
        self.figure.tight_layout()

    def set_plot_visibility(self, plot, visible: bool):
        """Show or hide a line; plot is the line key or a widget whose objectName is the key"""
        key = plot if isinstance(plot, str) else plot.objectName()
        self.plots[key].set_visible(visible)
        self.redraw()

    def clear_plot(self):
        for plot in self.plots.values():
            plot.set_data([], [])
        self.redraw()

    def toggle_autoscale(self):
        self.autoscale = not self.autoscale

    def set_log_scale(self, log: bool):
        """Switch the left y axis between log and linear; always rescales since zoomed limits may be invalid"""
        self.ax.set_yscale('log' if log else 'linear')
        self.rescale()
        self.redraw()
