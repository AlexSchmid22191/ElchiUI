# Merge notes

ElchiUI 0.1.0 was extracted from ElchiTools (HeaterControl), ElchiFlow, ElchiLab, ElchiMaps and Elchiplex.
Where they differed, **ElchiTools took precedence**. This file lists what changes for each app when it moves to
the package, so nothing comes as a surprise during migration.

## How the stylesheets were merged

1. All ElchiTools rules form `base.qss` unchanged, except that icon urls now use the `icons:` search path.
2. Rules from other apps were added to `base.qss` only if they target widgets or object names ElchiTools does not
   have, so they cannot change ElchiTools' look:
   - ElchiFlow: `ElchPressureBar`, `ElchPlotMenu QPushButton#Scale`
   - ElchiLab: `#CycleDialog`
   - ElchiMaps: `ElchRibbon QPushButton#ESV` / `#RSM`, `ElchEwaldControl`
   - Elchiplex: `ElchRelayControl`, `ElchPresets`
3. Rules that are unscoped (e.g. a bare `QPushButton {...}`) or scoped to shared widgets went into
   `compat_elchimaps.qss` (13 rules) and `compat_elchiplex.qss` (35 rules).
4. Rules with the same selector but different values: the ElchiTools value wins (listed below).

The matplotlib style is ElchiTools' `plot_style.mplstyle`. All icons and fonts with the same name were
byte-identical across apps, apart from the logos and ring icons described below.

## Per app changes

### ElchiFlow
- Menu buttons: hover `#373a62` → `#434778`, checked `#343760` → `#3c406b`, checked + hover `#373a62` → `#434778`.
- Menu combo boxes get `padding: 2px`; menu radio buttons get `padding: 0; margin: 0`.
- `App.mplstyle` set `xtick.labelsize` / `ytick.labelsize: 11`; the ElchiTools style does not. `ElchPlot` sets
  11 pt tick fonts in code, so plots made with it look the same.
- Logo: keeps its own pink head, now `ElchiHead_ElchiFlow.png` / `Logo_ElchiFlow.ico`.
- Ring icons `Ring_1/2/3.png` are now `Ring_Pink`, `Ring_Green`, `Ring_Yellow`.

### ElchiLab
- Status bar labels (`ElchStatusBar QLabel#label`): 10 pt → 8 pt.
- Menu buttons: checked `#434778` → `#3c406b`.
- Menu combo boxes get `padding: 2px`; menu radio buttons get `padding: 0; margin: 0`.

### ElchiMaps
- Menu buttons: checked `#434778` → `#3c406b`.
- Menu combo boxes get `padding: 2px`; menu radio buttons get `padding: 0; margin: 0`.
- Global `QCheckBox` rules and `ElchMenu QPushButton#Start/Clear/Export` icons: in `compat_elchimaps.qss`.
- Ring icons `Ring_Controller PV / Power / Sensor PV / Setpoint` are now `Ring_Pink / Green / Blue / Yellow`.

### Elchiplex
- Uses PySide2; the package needs PySide6, so Elchiplex has to be ported first.
- Almost all of its rules are unscoped (`QLabel`, `QPushButton`, `QCheckBox`, `QToolTip`, ...): in
  `compat_elchiplex.qss`. Its unscoped buttons use the older hover `#373a62` / checked `#343760`.
- Ring icons: `Ring_Controller PV` → `Ring_Purple`, `Ring_Power` → `Ring_Teal`, `Ring_Sensor PV` → `Ring_Sky`;
  `Ring_Setpoint` (pink) → ElchiTools' `Ring_Pink`, a slightly different render of the same colour.

## Widgets

The widgets are generalised from the ElchiTools versions; app-specific parts became parameters or Qt signals:

| ElchiTools | ElchiUI |
|---|---|
| `ElchTitlebar` reads `src.appinfo`, fixed license paths | `ElchTitlebar(AppInfo(...), documents={button text: path})` |
| `ElchRibbon` emits `gui_signals.emergency_shutdown` | `ElchRibbon.shutdown_requested` signal, `shutdown_button=False` to hide it |
| `ElchMenu` creates its sub menus | `ElchMenu({name: widget})` |
| `ElchPlot` with fixed lines and units | `ElchPlot({key: (color, 'left' / 'right')}, ylabel=..., right_ylabel=...)`, plus `set_log_scale` from ElchiFlow |
| `ElchPlotMenu` emits `gui_signals.start_log` etc. | `start_toggled(bool)`, `clear_requested`, `export_requested(str)` signals; `sources` and `controls` parameters |
| `ElchNotificationBar` connects to `engine_signals` | Generic `display_message`; the app connects its signals |

Small behaviour differences from the ElchiTools originals:
- `ElchPlot.add_data_point` redraws once per call instead of once per value.
- `set_plot_visibility` also redraws, so hiding a line shows immediately, not at the next data point.
- Deprecated Qt calls were replaced (`exec_` → `exec`, `globalPos` → `globalPosition`).
- Status bars and the main window layout stay in the apps: their content differs per app.
