---
name: debian
description: Inspect, configure, develop for and troubleshoot Debian Linux and MATE, including Marco, Caja, GTK themes, icons, panels, applets, shortcuts, native applications, games, GPU rendering, packages, services, automation, crash diagnosis and upstream contribution.
---

# Debian

Use native system interfaces and existing installed tools.
Discover the actual environment before making assumptions.

## Topic guides

Read only the guides relevant to the requested task.
Resolve guide paths relative to this SKILL.md using the exact
filenames in the index below. Read the relevant guide before
recommending tools or implementations. If a read fails, check
the indexed filename before proceeding.

- [Privileges](privileges.md): sandbox approval, Polkit and least-privilege execution.
- [Desktop](desktop.md): windows, workspaces, panels, reversible configuration, shortcuts, displays and input.
- [Shell](shell.md): shells, terminal, PATH, aliases and scripts.
- [Theming](theming.md): GTK, Marco, icons, cursors, fonts and wallpapers.
- [Applications](apps.md): launchers, MIME associations, native GUI development, panel applets, games and GPU rendering.
- [System](system.md): packages, hardware, services, networking and post-mortem crash diagnosis.
- [Hooks](hooks.md): scheduling, event triggers, autostart, crash notifications and interactive agent handoff.
- [Capture](capture.md): screenshots, clipboard, windows and visual verification.
- [Contribute](contribute.md): upstream contribution and Debian packaging.

## Environment discovery

- Distribution: /etc/os-release
- Packages: dpkg-query, apt-cache, apt
- Desktop: XDG_CURRENT_DESKTOP
- Session: XDG_SESSION_TYPE
- Available commands: command -v
- System and user services: systemctl, journalctl

## MATE desktop

Use installed GSettings schemas as the authority for
available settings, types, defaults and permitted values.

- Discover schemas: gsettings list-schemas
- Relocatable schemas: gsettings list-relocatable-schemas
- Discover keys: gsettings list-keys SCHEMA
- Documentation: gsettings describe SCHEMA KEY
- Current value: gsettings get SCHEMA KEY
- Valid values: gsettings range SCHEMA KEY
- Writability: gsettings writable SCHEMA KEY
- Stored configuration: dconf dump /org/mate/

Relevant namespaces include org.mate.interface,
org.mate.background, org.mate.Marco, org.mate.panel,
org.mate.caja and org.mate.terminal.

Discover exact schema names and keys before using them.

## Operating constraints

Follow privileges.md for authorisation whenever sandbox
restrictions or Linux privileges affect an operation.

- Inspect before modifying.
- Query only settings relevant to the requested task.
- Prefer batched reads over per-key subprocess loops.
- Bound enumeration using actual configured object counts.
- Keep command output concise; retain errors and relevant evidence.
- Prefer existing tools, configuration and conventions.
- Do not assume Ubuntu, GNOME, Arch or Wayland.
- Do not install dependencies without justification.
- Read-only requests must not modify system state.
- Record original values before changing settings.
- Verify changes and retain a rollback path.
- Respect sandbox and privilege boundaries.

## Authoritative references

- https://www.debian.org/doc/
- https://mate-desktop.org/docs/
- https://specifications.freedesktop.org/
- Installed manual pages and package documentation.
