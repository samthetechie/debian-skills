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

## Native application development

Select the smallest implementation appropriate to the task:

- Shell and Zenity: dialogs, selections, notifications
  and simple interactive wrappers around existing commands.
- Python and PyGObject GTK3: persistent windows, multiple
  controls, application state and asynchronous operations.
- C and GTK3: native components where compiled code or
  a specific integration requirement justifies it.

Do not introduce a new application framework merely
to implement a simple desktop utility.

### Runtime discovery

Check the actual interpreter and toolkit availability.
For Debian-packaged Python bindings, prefer /usr/bin/python3
unless the project already uses another verified interpreter.

    /usr/bin/python3 -c 'import gi; gi.require_version("Gtk", "3.0"); from gi.repository import Gtk'

For compiled GTK3 applications, check:

    pkg-config --exists gtk+-3.0

Do not assume runtime packages include development headers.

### GTK3 implementation

- Explicitly select Gtk 3.0 before importing Gtk.
- Reuse native widgets and existing desktop themes.
- Keep application logic separate from widget callbacks.
- Do not block the GTK main loop with network requests,
  subprocess waits or long-running operations.
- Use GLib timers or asynchronous operations where appropriate.
- Reuse existing scripts and service interfaces.
- Keep hardware and privileged execution outside GUI callbacks
  where existing controller interfaces provide that boundary.
- Use GtkBuilder for declarative interfaces when useful,
  not as a mandatory abstraction.

### Verification

- Validate Python syntax with the selected interpreter.
- Validate GtkBuilder files with gtk-builder-tool when used.
- Validate desktop entries with desktop-file-validate.
- Exercise actual application behaviour.
- Follow capture.md for visual verification.
- Follow privileges.md for privileged operations.

### Verified development environment

Positron, Debian 13, December 2026:

- Python 3.13.5.
- PyGObject 3.50.0.
- GTK3 3.24.49.
- GTK3 imports succeeded through both shell-resolved Python
  and /usr/bin/python3.
- Zenity 4.1.90.
- gtk-builder-tool and desktop-file-validate available.
- GCC and pkg-config available.
- GTK3 development headers absent.
- pkg-config could not resolve gtk+-3.0.
- Glade, gtk3-demo and gtk3-widget-factory absent.

These are observed capabilities, not mandatory dependencies.
Recheck availability on other systems.

### Development references

- https://docs.gtk.org/gtk3/
- https://pygobject.gnome.org/
- https://python-gtk-3-tutorial.readthedocs.io/en/latest/
- https://docs.gtk.org/glib/
- man zenity
- man gtk-builder-tool

### Verified native graphical execution

Native execution on Positron successfully demonstrated:
- GTK3 window creation using /usr/bin/python3.
- BlackMATE theme inheritance.
- Button signal handling and widget state changes.
- GLib timer callbacks and clean application shutdown.
- X11 window capture using ImageMagick import.

The repository contains tests/gtk3-smoke.py for repeatable
verification.

Programmatic widget activation was tested, not physical
mouse input.

Agent graphical execution was subsequently verified using
Codex 0.179.0 with workspace-write and on-request approval.
The initial sandboxed execution failed GTK initialisation.
After command-specific approval, the same test passed
without root privileges or additional packages.

Follow privileges.md when graphical session access is blocked.

## Native MATE panel applet development

Prefer existing panel applets before implementing custom
widgets. The Command Applet can display script output
without additional dependencies; see desktop.md.

For custom interactive widgets, use Python, PyGObject,
GTK3 and the native MatePanelApplet 4.0 API.

Optional development dependency:
    gir1.2-matepanelapplet-4.0

Verified on Debian 13 with MATE panel 1.27.1-4.1.
Installing the introspection package required 54.3 kB
of additional disk space and no other package changes.

Use an out-of-process factory:

    MatePanelApplet.Applet.factory_main(
        factory_id,
        True,
        MatePanelApplet.Applet.__gtype__,
        callback,
        None
    )

The factory registers on the session D-Bus as:
    org.mate.panel.applet.FACTORY_ID

The callback receives the applet instance, applet IID
and optional user data. Populate the applet with GTK3
widgets and return True for a supported IID.

### Development and verification

Use MATE_PANEL_APPLETS_DIR to supply temporary
.mate-panel-applet metadata to mate-panel-test-applets.

The metadata contains an [Applet Factory] section
and a section named after the applet identifier.
Use InProcess=false for the Python factory.

Start the factory explicitly during development.
Load the applet using:

    mate-panel-test-applets \
        --iid=FACTORY_ID::APPLET_ID \
        --prefs-path=UNIQUE_SETTINGS_PATH \
        --size=medium \
        --orient=top

Always supply an explicit preferences path. Omitting
it produced GLib critical warnings during testing.
Providing it eliminated the observed warnings.

Verify factory registration, widget instantiation,
interaction and runtime diagnostics independently.

Reference implementation and regression test:
    tests/mate-applet-smoke.py
    tests/mate-applet-smoke.sh

These files are in the debian-skills repository root,
one directory above the debian skill directory.

Run the test from the repository:
    ./tests/mate-applet-smoke.sh

Click the test button. The harness automatically
terminates the test container after successful
interaction.

Verified end-to-end execution: 3.570 seconds,
including human interaction, with no runtime warnings.

Development testing requires no root privileges,
permanent metadata installation or live panel changes.

Permanent applet deployment and automatic D-Bus
activation of custom factories remain unverified.

### Test design

Use observable completion conditions rather than
fixed delays. Timeouts bound failure duration; they
must not unnecessarily delay successful tests.

Clean up temporary processes, metadata and settings.
Preserve existing panel configuration.
