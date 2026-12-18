# Debian desktop applications

Prefer existing applications, scripts and native desktop
integration over new frameworks or dependencies.

## Application discovery

- command -v: executable availability.
- dpkg-query: installed Debian packages.
- apt-cache: package metadata.
- xdg-mime: default application associations.
- xdg-open: open files and URLs.

Distinguish installed packages, standalone executables
and desktop entries.

## Desktop entries

Discover application directories using XDG conventions:
- ~/.local/share/applications
- /usr/local/share/applications
- /usr/share/applications
- Additional directories in XDG_DATA_DIRS.

Inspect existing desktop entries before creating new ones.
Respect XDG_DATA_HOME and XDG_DATA_DIRS precedence.
Distinguish the primary Desktop Entry group from Desktop Action groups.
Inspect ~/.config/mate/panel2.d/default/launchers/ for panel-specific launchers when present.

Relevant Desktop Entry fields:
- Name
- Exec
- Icon
- Type
- Terminal
- Categories
- MimeType
- Path

Follow Desktop Entry Specification quoting and field codes.
Exec is not implicitly evaluated by a shell.
Use an existing executable script for complex commands.

Validate with desktop-file-validate when available.
Do not install validation tools merely for inspection.

## MATE launchers

Inspect existing panel objects and launcher locations.
Follow desktop.md for panel configuration and dconf access.
Preserve existing panel layout and object identifiers.

Follow theming.md for icon selection and SVG assets.

## Default applications

- xdg-mime query filetype FILE
- xdg-mime query default MIME_TYPE
- xdg-settings get default-web-browser

Inspect existing associations and mimeapps.list files.
Change defaults only when explicitly requested.

## Lightweight desktop utilities

Prefer existing scripts and Zenity for simple dialogs.
Use native GTK3 interfaces for persistent desktop applications
when justified by requirements.

Reuse existing interpreters, executable directories,
desktop conventions and visual themes.

Do not introduce Electron, web servers or background
services for simple local desktop utilities without need.

## Verification

Validate desktop entry syntax.
Verify executable and icon paths.
Test application launching when authorised.
Preserve existing associations and configuration.

## References

- https://specifications.freedesktop.org/desktop-entry-spec/latest/
- https://specifications.freedesktop.org/mime-apps-spec/latest/
- https://specifications.freedesktop.org/basedir-spec/latest/
- man xdg-mime
- man xdg-open
- man zenity
