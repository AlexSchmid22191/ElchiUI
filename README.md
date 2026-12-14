# ElchiUI

Shared look and widgets of the Elchi applications (ElchiTools, ElchiFlow, ElchiLab, ElchiMaps, Elchiplex):
Qt stylesheets, icons, the Roboto fonts, the matplotlib plot style, the colour palette and the common frame widgets.

## Installation

During development, link a local checkout into an app's virtual environment, so changes show up immediately:

```
pip install -e ../ElchiUI
```

For releases, pin a tagged version in the app's `requirements.txt`:

```
elchi_ui @ git+https://github.com/AlexSchmid22191/ElchiUI.git@v0.1.0
```

## Usage

```python
import elchi_ui
from elchi_ui import palette
from elchi_ui.widgets import AppInfo, ElchMenu, ElchNotificationBar, ElchPlot, ElchPlotMenu, ElchRibbon, ElchTitlebar

window = ElchMainWindow()
elchi_ui.apply_theme(window)                                  # fonts, icons and base stylesheet
elchi_ui.apply_theme(window, extra=['Styles/app_extra.qss'])  # ... plus the app's own rules on top

plot = ElchPlot({'Sensor PV': (palette.BLUE, 'left'), 'Power': (palette.GREEN, 'right')},
                ylabel='Temperature (°C)', right_ylabel='Power (%)')
plot_menu = ElchPlotMenu(sources=['Sensor PV', 'Power'])
plot_menu.buttons['Autoscale'].clicked.connect(plot.toggle_autoscale)
plot_menu.buttons['Zoom'].clicked.connect(plot.toolbar.zoom)
plot_menu.check_group.buttonToggled.connect(plot.set_plot_visibility)
```

| Module | Contents |
|---|---|
| `elchi_ui.theme` | `apply_theme`, `load_stylesheet`, `register_qt_resources`, `use_plot_style`, `icon_path` |
| `elchi_ui.palette` | Window colours (`PANEL`, `TEXT`, `HOVER`, ...) and data colours (`BLUE`, `GREEN`, `PINK`, ...) |
| `elchi_ui.widgets` | `ElchTitlebar` + `AppInfo`, `ElchRibbon`, `ElchMenu`, `ElchPlot`, `ElchPlotMenu`, `ElchNotificationBar` |

### Resources

- `resources/qss/base.qss`: the base stylesheet. Icons are referenced as `url(icons:Name.png)`; the `icons:`
  search path is registered by `apply_theme` / `register_qt_resources`, so it works from any working directory.
- `resources/qss/compat_*.qss`: rules that only one app uses and that are unscoped or would restyle other apps'
  widgets. Load them with `extra=['compat_elchiplex']` until the app is moved to the base rules.
- `resources/icons/`: all icons. Ring icons are named by colour (`Ring_Blue.png`, ...), matching `palette`.
  App logos: `ElchiHead.png` (ElchiTools, default), `ElchiHead_ElchiFlow.png`, `ElchiHead_NoText_Green.png`,
  `Logo.ico`, `Logo_ElchiFlow.ico`.
- `resources/plot_style.mplstyle`, `resources/fonts/` (Roboto, Apache License 2.0).

Widgets keep the class names the stylesheet selects on (`ElchMenu`, `ElchPlotMenu`, `ElchRibbon`, ...), and Qt
style selectors also match subclasses, so apps can subclass them freely.

### PyInstaller

The package registers a PyInstaller hook, so the resources are bundled automatically: no `.spec` changes needed.

## Origin

Extracted from the Elchi apps; where they differed, ElchiTools (HeaterControl) took precedence.
See [MERGE_NOTES.md](MERGE_NOTES.md) for what changes visually for each app when it switches to this package.

## License

GPL-3.0-or-later. The Roboto fonts are licensed under the Apache License 2.0
(`src/elchi_ui/resources/fonts/LICENSE-Roboto.txt`).
