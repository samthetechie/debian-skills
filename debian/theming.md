# Debian MATE theming

Use native MATE, GTK and freedesktop theme mechanisms.
Reuse installed themes before creating new ones.

## Reference environment

Verified on the reference system:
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

## Isolated theme development

Test GTK3 themes without changing persistent desktop settings:

    GTK_THEME=Adwaita APPLICATION

For visual regression testing, reuse tests/gtk3-smoke.py:

    GTK_THEME=Adwaita GTK_TEST_CAPTURE=/tmp/adwaita.png \
        /usr/bin/python3 tests/gtk3-smoke.py

Compare decoded image pixels rather than file hashes:

    compare -metric RMSE baseline.png candidate.png difference.png

ImageMagick compare returns 1 when images differ.
Distinguish this from execution errors.

## Verified theme override behaviour

Tested on the reference system with GTK 3.24.49:

- GTK_THEME=BlackMATE rendered a dark interface.
- GTK_THEME=Adwaita rendered a light interface.
- Both reported BlackMATE through gtk-theme-name.
- Background pixels differed: RGB(59,59,62) versus
  RGB(246,245,244).
- Normalised pixel RMSE was 0.714102.
- Persistent desktop GTK configuration remained unchanged.

Do not rely solely on gtk-theme-name to verify an
environment-variable theme override.

GTK_THEME does not independently select Marco decorations,
icon themes or cursor themes.

## Existing theme reference

BlackMATE is supplied by the Debian mate-themes package.

Reference structure:
- index.theme: composite theme metadata.
- gtk-3.0/gtk.css: imports gtk-main.css.
- gtk-3.0/gtk-dark.css: imports gtk-main-dark.css.
- gtk-3.0/: widget styles, application styles and assets.
- gtk-2.0/: legacy application styling.
- metacity-1/: Marco-compatible decoration definitions.

Inspect existing stylesheet imports and asset references.
Never edit package-managed theme files directly.
Develop custom themes in a separate user-owned directory.

## Custom GTK3 theme development

A minimal GTK3 theme requires a stylesheet at:

    $XDG_DATA_HOME/themes/THEME_NAME/gtk-3.0/gtk.css

For isolated development, use a temporary XDG_DATA_HOME
and select the theme for the application process:

    XDG_DATA_HOME=TEMP_DIRECTORY GTK_THEME=THEME_NAME APPLICATION

This avoids installing a theme permanently or changing
the active desktop configuration.

The temporary XDG_DATA_HOME also affects other XDG data
lookups within the application process.

For complete desktop themes, inspect existing theme
metadata, GTK assets, Marco decorations and icon inheritance.

## Verified custom theme creation

Tested on the reference system with GTK 3.24.49.

A temporary custom theme specified window background
colour #243b53. The captured background pixel matched
RGB(36,59,83) exactly.

The application reported BlackMATE through gtk-theme-name,
despite rendering the custom stylesheet correctly.

Persistent desktop configuration remained unchanged.

The repository contains tests/gtk3-theme-smoke.sh
to reproduce this experiment.

For graphical sandbox restrictions, follow privileges.md.
