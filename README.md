# Debian Agent Skills

Give your AI agent native Debian desktop skills.

Inspect, customise, extend and troubleshoot your Linux
desktop using natural language and existing system interfaces.

Built for Debian and MATE.

## What can I ask my agent to do?

- Create a desktop launcher with a suitable icon.
- Customise my desktop theme.
- Build a native panel applet.
- Create a small graphical application.
- Investigate why a system service is failing.
- Configure keyboard shortcuts and scheduled tasks.
- Build a hardware-accelerated game.
- Diagnose an application crash.
- Modify my desktop and verify that the original configuration can be restored.
- Notify me when an application crashes and offer interactive diagnosis.

The skills guide agents towards native tools, existing
configuration mechanisms and observable verification.

## Design principles

- Discover before modifying.
- Reuse existing tools and infrastructure.
- Prefer native desktop and operating-system interfaces.
- Respect sandbox and Linux privilege boundaries.
- Verify results rather than assume success.
- Load only the guidance relevant to the task.

No additional agent runtime or skill manager is required.

## Requirements

Tested reference environment:

- Debian 13 (Trixie)
- MATE 1.26 on X11
- OpenAI Codex CLI 0.179.0

Other desktops and agents may work but have not yet
been systematically tested.

Individual tasks may require additional native packages.
The skills guide agents to discover these as needed.

## Installation

Clone this repository and run the following from its root:

    mkdir -p ~/.agents/skills
    ln -s "$(pwd)/debian" ~/.agents/skills/debian

If the destination already exists, inspect it first.
Do not overwrite an existing skill.

No root privileges are required.

## Usage

Start Codex with command-specific approval:

    codex --sandbox workspace-write --ask-for-approval on-request

For inspection-only tasks:

    codex --sandbox read-only --ask-for-approval on-request

Invoke the skill explicitly using `$debian`, or ask
a relevant operating-system question.

### Automatic routing

For more reliable implicit skill selection, add the
following instruction to your existing `~/.codex/AGENTS.md`:

    For tasks concerning the local operating system, desktop,
    themes, icons, windows, panels, applications, packages,
    services or system configuration, read
    ~/.agents/skills/debian/SKILL.md and its relevant guides first.
    Discover the actual desktop and session before selecting
    configuration interfaces. Never assume GNOME or Wayland.
    Follow the Debian skill for native system integration,
    verification and privilege handling.

Preserve any existing agent instructions.

## Skills

| Guide | Capabilities |
|---|---|
| [Desktop](debian/desktop.md) | Windows, panels, workspaces, shortcuts and input |
| [Shell](debian/shell.md) | Shells, terminals and scripts |
| [Theming](debian/theming.md) | GTK, Marco, icons, cursors and fonts |
| [Applications](debian/apps.md) | Native applications, applets, games and GPU rendering |
| [System](debian/system.md) | Packages, services, hardware and diagnostics |
| [Hooks](debian/hooks.md) | Scheduling, autostart and event-driven automation |
| [Capture](debian/capture.md) | Screenshots, clipboard and visual verification |
| [Privileges](debian/privileges.md) | Sandbox approval and Linux authentication |
| [Contribute](debian/contribute.md) | Upstream development and Debian packaging |

## Native integration

The project includes reusable executable resources for operations
where deterministic implementation is preferable to generated commands.

- [MATE panel launcher](debian/scripts/mate-panel-launcher.py): create,
  inspect and remove native panel launchers.
- [Crash notifications](debian/scripts/crash-notify.py): connect native
  crash events to actionable desktop notifications and interactive Codex
  diagnosis.

Crash notifications are optional. See the [hooks guide](debian/hooks.md)
for requirements, activation, removal and limitations.

No agent is invoked automatically when an application crashes.
The user explicitly selects Diagnose.

## Verification

The project includes native graphical regression tests
for GTK3 applications, custom themes and MATE panel applets,
alongside crash notification regression tests.

See [VERIFICATION.md](VERIFICATION.md) for experimental
results, tested capabilities and known limitations.

## Updating

From the repository directory:

    git pull --ff-only

The installation symlink continues to reference the
updated skills.

## Uninstalling

If optional crash notifications are enabled, remove their autostart
entry and stop the listener as described in the hooks guide first.

Remove the installation symlink:

    unlink ~/.agents/skills/debian

Remove the optional routing instruction from your agent
configuration if you added it.

This does not undo desktop or system changes made during
previous agent sessions.

## Contributing

Experiments, bug reports, compatibility findings and
improvements are welcome.

Prefer native interfaces, reproducible tests and documented
observations over speculative configuration advice.

This is an independent community project, not an official
Debian, MATE or OpenAI project.

## Licence

[MIT](LICENSE)
