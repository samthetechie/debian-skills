# MATE desktop configuration

Use the current session and installed schemas as authority.
Do not assume GNOME, Hyprland or Wayland.

## Configuration interfaces

- GSettings: typed settings, descriptions and valid ranges.
- dconf: stored values and subtree backup.
- XRandR: current X11 display topology.
- XInput: current X11 input devices.

Check command availability before use.

## Window management and workspaces

Discover schemas under org.mate.Marco.

- general: window manager behaviour and workspaces.
- global-keybindings: desktop shortcuts.
- window-keybindings: window operations.
- keybinding-commands: custom command bindings.
- workspace-names: workspace labels.

Inspect exact keys and existing bindings before changing them.
Check for shortcut conflicts.

## Panels and applets

Inspect org.mate.panel and relocatable panel schemas.

Use dconf dump /org/mate/panel/ to inspect stored layout.
Preserve existing panel and object identifiers.
Do not reset or replace the entire panel configuration
to modify an individual object.

## Displays and input

On X11, inspect with xrandr --query and xinput list.
Discover installed MATE peripheral schemas.

Distinguish temporary X11 changes from persistent
desktop configuration.

## Changes and verification

Record original settings before modification.
Check gsettings range and writable before setting values.
Verify using gsettings get and observable desktop behaviour.

For dconf runtime permission errors, distinguish sandbox
restrictions from actual desktop configuration failures.
Do not bypass sandbox restrictions automatically.

## References

- https://mate-desktop.org/docs/
- https://github.com/mate-desktop/marco
- https://github.com/mate-desktop/mate-panel
- Installed GSettings schemas and manual pages.

## Codex sandbox compatibility

Verified on Debian 13.8, MATE 1.26.1, X11,
Codex 0.171.0.

The read-only sandbox prevents dconf from creating
its runtime file, producing dconf-CRITICAL warnings.

The following configuration was tested successfully
as a filesystem-access workaround:

    --sandbox workspace-write --add-dir "$XDG_RUNTIME_DIR/dconf"

Verified: gsettings returned the correct configured
GTK theme with empty stderr.

This also permits workspace writes. Do not treat it
as a strictly read-only sandbox.

Prefer command-specific authorisation as described in
privileges.md when native desktop access is required.

Do not suppress errors, change filesystem permissions,
or disable sandboxing to resolve this issue.

## Efficient inspection

- Query only relevant settings.
- Prefer gsettings list-recursively SCHEMA over per-key loops.
- Read only the configured number of workspace names.
- Use targeted dconf dumps for panel configuration.
- Avoid dumping unrelated settings into model context.

## Privilege authorisation

Follow privileges.md when sandbox restrictions prevent
required operations.

Prefer narrowly scoped, explicitly approved native
execution over indirect or incomplete measurements.

Do not confuse sandbox restrictions with a need for root.
