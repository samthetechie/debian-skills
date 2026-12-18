# Debian MATE theming

Use native MATE, GTK and freedesktop theme mechanisms.
Reuse installed themes before creating new ones.

## Reference environment

Verified on Positron:
- Debian 13.8, MATE 1.26.1, X11.
- GTK theme: BlackMATE.
- Icon theme: mate.
- Desktop font: Noto Sans 10.

These are reference values, not enforced defaults.
Discover current settings before making changes.

## Configuration

Discover installed schemas and relevant keys:
- org.mate.interface: GTK, icons and fonts.
- org.mate.Marco.general: window decoration theme.
- org.mate.background: wallpaper and background.
- org.mate.peripherals-mouse: cursor-theme and cursor-size.

Do not assume cursor settings belong to org.mate.interface.
Follow desktop.md for dconf sandbox compatibility.

## Theme discovery

Inspect existing directories:
- /usr/share/themes
- ~/.themes
- $XDG_DATA_HOME/themes (default ~/.local/share/themes)

Distinguish GTK application styling from Marco window
decorations. Inspect theme contents and compatibility.

## Icons and cursors

Inspect existing icon search directories:
- /usr/share/icons
- /usr/share/pixmaps
- ~/.icons
- $XDG_DATA_HOME/icons (default ~/.local/share/icons)

Follow the freedesktop Icon Theme Specification.
Inspect index.theme, directory definitions and inheritance.
Verify cursor assets separately in cursors/ directories.
Resolve inherited themes before reporting asset locations.
Discover exact schema names before querying settings.
Distinguish standalone SVG assets from installed icon themes.

For launcher icons, use an existing theme icon name or
an absolute image path in the desktop entry.

Reuse existing SVG collections such as Lucide when available.
Do not download or duplicate an existing collection.

## Fonts

Use fontconfig to inspect installed fonts:
- fc-list
- fc-match

Query relevant families rather than dumping all fonts.
Distinguish desktop, document and monospace font settings.

## Verification

Record original settings before modification.
Check theme assets exist and settings are writable.
Verify both configured values and visible behaviour.
Do not restart the desktop unnecessarily.

## References

- https://mate-desktop.org/docs/artist/gtk-themes/
- https://mate-desktop.org/docs/artist/icon-themes/
- https://specifications.freedesktop.org/icon-theme-spec/latest/
- https://specifications.freedesktop.org/desktop-entry-spec/latest/
- man fc-match
- man gsettings
