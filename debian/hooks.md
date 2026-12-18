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
