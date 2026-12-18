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

## Native Command Applet

Prefer the existing MATE Command Applet for displaying
periodically updated command output in the panel.

Verified on the reference system with MATE panel 1.27.1-4.1:

- Applet IID: CommandAppletFactory::CommandApplet
- Executable: /usr/lib/mate-applets/command-applet
- Relocatable schema: org.mate.panel.applet.command
- Configuration keys: command, interval, show-icon, width.

Use lightweight, bounded commands that terminate promptly.
Avoid expensive polling and unintended side effects.
Reuse existing scripts and measurement interfaces.

## Isolated applet testing

MATE provides /usr/bin/mate-panel-test-applets.

Supported options include:
- --iid
- --prefs-path
- --size
- --orient
- --display

The Command Applet was successfully exercised using
a dedicated temporary preferences path and a harmless
printf command.

Use a unique preferences path for each test.
Remove only that temporary configuration afterwards.

A timeout exit status of 124 is expected when using
timeout to terminate the test container. It does not
independently establish successful applet rendering.

No live panel layout changes are necessary for this test.

Use dpkg-query to determine the installed panel version.
The mate-panel --version option was not supported in
the verified environment.

## Preserve the active desktop session

Avoid logout, reboot and full desktop session restarts
when a narrower component reload can achieve the same
result.

Prefer native component replacement mechanisms.
Check supported options before execution.

Preserve open applications, terminals, workspaces
and ongoing engineering work. Restart only the
component that needs to inherit the changed
configuration.

### Reload MATE panel environment

On Debian 13 with LightDM and MATE X11, ~/.xsessionrc
provides persistent session environment configuration.

To apply changes to the running panel without logging out:

    bash -c '. "$HOME/.xsessionrc"; nohup mate-panel --replace >/tmp/mate-panel-replace.log 2>&1 &'

Verify environment inheritance through /proc/PID/environ.

This procedure successfully applied MATE_PANEL_APPLETS_DIR
while preserving the active desktop session.

## Reversible dconf configuration

Tested with dconf-cli 0.40.0 on Debian 13.

An isolated configuration experiment verified that:
- dconf dump captures stored configuration.
- dconf load merges values into the existing subtree.
- Keys introduced after a backup survive load alone.
- Recursive reset followed by load restored the exact
  original stored configuration, verified using diff.

Prefer targeted restoration of individual changed keys.

When restoring an entire subtree:
- Retain the original backup until verification succeeds.
- Inspect the backup and confirm the exact target path.
- Obtain authorisation before recursive reset.
- Account for failure between reset and load.
- Compare the restored dump against the original.

Stored configuration equivalence does not establish
effective schema defaults or live graphical equivalence.

Panel launcher files are stored separately from dconf.
A dconf backup alone is not a complete panel backup.

### Verified live panel modification and rollback

Tested with MATE panel 1.27.1-4.1 on X11.

The top panel size was changed through:

    gsettings set \
        org.mate.panel.toplevel:/org/mate/panel/toplevels/top/ \
        size 40

Measured results:
- Configured size: 24 -> 40 -> 24.
- X11 window height: 26 -> 41 -> 26 pixels.
- Bottom panel geometry remained unchanged.
- Top panel window identity remained unchanged.
- Complete panel dconf dumps matched after restoration.
- No panel restart or logout was required.

For reversible changes:
- Capture both effective and explicitly stored values.
- Preserve the original configuration before modification.
- Restore an explicitly stored value using dconf write.
- Restore an originally unset key using dconf reset.
- Verify actual graphical behaviour using xwininfo.
- Compare configuration dumps before and after.
- Retain backups until verification succeeds.

A shell exit trap can assist recovery during controlled
experiments but cannot protect against SIGKILL or power loss.

Configured dimensions need not equal rendered geometry.
Discover actual panel identifiers and geometry rather
than assuming the reference system's configuration.

### Verified native panel launcher lifecycle

Creating a custom application launcher through the MATE
panel interface produced three persistent changes:

- A desktop entry in ~/.config/mate/panel2.d/default/launchers/.
- A new object under /org/mate/panel/objects/.
- The object ID appended to general/object-id-list.

The new object contained four explicitly stored keys:
launcher-location, object-type, position and toplevel-id.

MATE reused an available object identifier. Do not assume
that new identifiers are monotonically increasing.

The launcher successfully executed a Zenity dialogue.

Native Remove From Panel restored both the original dconf
dump and launcher directory contents, verified using diff.
No residual object configuration remained.

Programmatic creation and removal require separate
verification. Do not assume that directly modifying the
object list reproduces all native cleanup behaviour.

### Programmatic panel launcher lifecycle

Prefer the verified executable implementation in
`scripts/mate-panel-launcher.py`, relative to this guide.
Inspect its `--help` before use. Do not reconstruct the
implementation from the reference procedure below.

The script provides create, inspect and remove operations.
Discover the actual panel and suitable position first.
Capture the configuration and launcher directory before
mutation when exact restoration is required.

Use scoped host execution approval for the script when
live session access is restricted. Verify its exit status
and output before proceeding.

The implementation has passed native creation, removal,
exact restoration and invalid desktop entry recovery tests.
Recovery from interrupted GSettings writes, concurrent
modifications and abrupt termination remains unverified.

Verified on MATE panel 1.27.1-4.1 under X11.

Graphical automation is not required to create or remove
a live panel launcher. Use native GSettings interfaces.

Before creation:
- Discover the actual panel ID and suitable position.
- Select an unused object ID.
- Verify that its configuration subtree is empty.
- Verify that the desktop filename does not already exist.
- Capture the panel dconf dump and launcher directory.

Create and validate the desktop entry in:
~/.config/mate/panel2.d/default/launchers/

Configure the object before registering it:

    SCHEMA="org.mate.panel.object:/org/mate/panel/objects/$ID/"

    gsettings set "$SCHEMA" object-type launcher
    gsettings set "$SCHEMA" launcher-location "$FILENAME"
    gsettings set "$SCHEMA" position "$POSITION"
    gsettings set "$SCHEMA" toplevel-id "$PANEL"

Register the object last. Use Debian's system Python
and Gio to manipulate the string array safely:

    /usr/bin/python3 - "$ID" <<'PY'
    import sys
    from gi.repository import Gio

    object_id = sys.argv[1]
    settings = Gio.Settings.new("org.mate.panel")
    ids = settings.get_strv("object-id-list")
    assert object_id not in ids
    assert settings.set_strv("object-id-list", ids + [object_id])
    Gio.Settings.sync()
    PY

The running panel displayed the new launcher without
requiring a restart. Clicking it executed its command.

To remove the object, unregister only its ID:

    /usr/bin/python3 - "$ID" <<'PY'
    import sys
    from gi.repository import Gio

    object_id = sys.argv[1]
    settings = Gio.Settings.new("org.mate.panel")
    ids = settings.get_strv("object-id-list")
    assert ids.count(object_id) == 1
    assert settings.set_strv(
        "object-id-list",
        [i for i in ids if i != object_id]
    )
    Gio.Settings.sync()
    PY

In the tested lifecycle, MATE automatically removed
both the object configuration and its panel-owned
desktop entry after unregistration.

Verify cleanup before attempting manual deletion.
Compare the complete configuration dump and launcher
directory against the original baseline.

Do not assume automatic deletion applies to external
desktop entries or every other panel object type.

Use scoped host approval if the agent sandbox prevents
access to the live dconf session. Lack of graphical
automation is not a blocker for this procedure.

Do not restart the panel or reset its configuration
merely to create or remove a launcher.
