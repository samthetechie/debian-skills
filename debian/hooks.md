# Debian hooks and automation

Reuse native scheduling and event mechanisms.
Inspect existing automation before introducing new mechanisms.

## Mechanism selection

- systemd timers: scheduled execution.
- systemd path units: filesystem-triggered execution.
- systemd services: managed processes and lifecycle.
- XDG autostart: graphical session startup.
- MATE shortcuts: user-triggered commands.
- udev rules: hardware events.
- NetworkManager dispatcher: network events.
- Cron: existing scheduled jobs.
- Shell hooks: shell-specific lifecycle events.

Choose the mechanism matching the actual trigger.
Do not introduce a persistent polling process when
a native event mechanism is sufficient.

## Discovery

Inspect relevant existing configuration:

Systemd:
- ~/.config/systemd/user/
- /etc/systemd/system/
- /usr/lib/systemd/system/
- /usr/lib/systemd/user/

Graphical autostart:
- ~/.config/autostart/
- /etc/xdg/autostart/

Hardware events:
- /etc/udev/rules.d/
- /usr/lib/udev/rules.d/

Network events:
- /etc/NetworkManager/dispatcher.d/
- /usr/lib/NetworkManager/dispatcher.d/

Respect configured XDG directories and systemd unit
search paths rather than assuming defaults.

## Systemd automation

Distinguish system and user units.
Inspect existing unit definitions, dependencies and overrides.

Use systemctl list-timers and systemctl --user list-timers
when bus access is available.

Distinguish installed unit files from loaded, enabled
and actively running units.

Follow system.md for verified sandbox limitations.
Static configuration inspection does not establish
runtime service or timer state.

## Graphical session automation

Follow the XDG Autostart Specification.
Inspect Hidden, OnlyShowIn, NotShowIn and TryExec.

Use desktop.md for MATE shortcuts and session settings.
Use apps.md for desktop entry syntax.
Use shell.md for existing scripts and shell integration.

Do not assume graphical session environment variables
are available to system services or scheduled jobs.

## Implementation

Reuse existing executable scripts.
Use absolute paths where execution environments differ.
Keep event handlers bounded and non-interactive.
Avoid overlapping executions and duplicate triggers.
Preserve existing automation and dependencies.

Do not enable or start automation without authorisation.
Do not trigger hardware or network events merely to inspect them.

## Verification

Validate configuration before activation.
Use systemd-analyze verify for applicable unit files.
Validate scripts using their actual interpreter.
Test handlers independently of their triggers where safe.
Verify trigger, execution, exit status and observable result.
Retain a rollback path.

## References

- man systemd.timer
- man systemd.path
- man systemd.service
- man systemd.unit
- man systemd-analyze
- man udev
- man NetworkManager-dispatcher
- man crontab
- https://specifications.freedesktop.org/autostart-spec/latest/

## Verified inspection behaviour

On the reference system, static user systemd unit inspection and
XDG autostart discovery succeeded.

Use find with quoted filename patterns for optional
unit types. Follow shell.md for Zsh glob handling.

Use dpkg-query -S to distinguish package-owned
autostart entries from locally maintained entries.

Inspect user configuration first when asked about
custom automation. Limit enumeration and file reads
to the requested number of examples.

WantedBy describes an installation relationship.
It does not prove enablement, activation or execution.

The user systemd bus is inaccessible in the tested
read-only sandbox. Follow system.md.
Do not repeatedly query an inaccessible bus.

## Privilege authorisation

Follow privileges.md when sandbox restrictions prevent
required operations.

Prefer narrowly scoped, explicitly approved native
execution over indirect or incomplete measurements.

Do not confuse sandbox restrictions with a need for root.

## Crash notifications and interactive diagnosis

The optional `scripts/crash-notify.py` adapter connects native
systemd-coredump journal events to actionable MATE notifications.

### Requirements

- Configured and operational systemd-coredump.
- Access to the current user's crash journal records.
- Python 3 with PyGObject.
- libnotify-bin, MATE notification daemon and MATE Terminal.
- An installed and authenticated Codex CLI.
- A graphical session with XDG_RUNTIME_DIR and session D-Bus.

### Behaviour

- Subscribes to new crash events using journalctl --follow.
- Filters by crash message ID, current UID and trusted collector
  executable metadata.
- Presents Diagnose and Dismiss notification actions.
- Launches interactive Codex only when Diagnose is selected.
- Uses read-only sandboxing with on-request approval.
- Passes crash identity rather than raw core contents.
- Limits outstanding notifications to four.
- Suppresses excess notifications without deleting crash records.
- Uses a runtime advisory lock to prevent multiple listeners.
- Reports worker exceptions and unexpected journal termination.

### Foreground operation

Run the following from the installed skill directory:

    ./scripts/crash-notify.py

Restrict notifications to a specific executable during testing:

    ./scripts/crash-notify.py --exe /absolute/path/to/executable

Stop foreground operation with Ctrl+C.

### Optional MATE autostart

Create a user-local XDG autostart desktop entry at:

    ${XDG_CONFIG_HOME:-$HOME/.config}/autostart/debian-skills-crash-notify.desktop

Use the following desktop entry, replacing SCRIPT_PATH with the
absolute path to the installed crash-notify.py executable:

    [Desktop Entry]
    Type=Application
    Name=Crash Diagnostics
    Comment=Diagnose application crashes with Codex
    Exec=/usr/bin/python3 "SCRIPT_PATH"
    Icon=dialog-error
    Terminal=false
    OnlyShowIn=MATE;

Validate with desktop-file-validate. Activate immediately using
gio launch with the desktop entry path. No logout is required.

### Removal

Remove the user-local autostart entry. Identify the running
adapter and its journalctl child using ps or pgrep. Stop only
those verified processes. Confirm both have exited.

Removing the adapter does not remove systemd-coredump or any
stored crash records.

### Limitations

- XDG autostart does not provide automatic restart supervision.
- Actual login and logout lifecycle behaviour remains unverified.
- Events occurring while the listener is stopped are not replayed.
- Excess notifications are deliberately suppressed under saturation.
- The concurrency mechanism has been tested independently, not
  under a real application crash storm.
- Agent privacy instructions are not deterministic enforcement.
- The collector executable filter is not a comprehensive security
  boundary against a compromised host.
- The adapter does not enable or configure core collection.
