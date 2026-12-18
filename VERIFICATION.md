# Development and verification record

Native desktop and system administration skills for
coding agents on Debian Linux, inspired by Omarchy.

## Design

- Native Linux and desktop interfaces.
- Progressive disclosure through topic-specific guides.
- Reuse existing tools and infrastructure.
- Least-privilege execution and explicit authorisation.
- Evidence-based inspection and verification.
- No additional runtime dependencies.

## Reference environment

- Debian 13 (Trixie)
- MATE 1.26, X11
- Zsh
- OpenAI Codex CLI 0.171.0

## Installation

From the repository root:

    mkdir -p ~/.agents/skills
    ln -s "$(pwd)/debian" ~/.agents/skills/debian

Do not overwrite an existing skill without inspecting it.

## Usage

Interactive engineering:

    codex --sandbox workspace-write --ask-for-approval on-request

Inspection:

    codex --sandbox read-only --ask-for-approval on-request

Invoke the skill using $debian.

## Guides

| Guide | Purpose |
|---|---|
| SKILL.md | Entry point and operating constraints |
| privileges.md | Sandbox approval and Linux authentication |
| desktop.md | MATE desktop configuration |
| shell.md | Shell and terminal integration |
| theming.md | Themes, icons, fonts and wallpapers |
| apps.md | Applications and desktop integration |
| system.md | System administration and diagnostics |
| hooks.md | Scheduling and event-driven automation |
| capture.md | Capture and visual verification |

## Verification status

All seven original topic guides and the foundation
have been exercised through Codex.

Sandbox restrictions and native authorisation mechanisms
are documented alongside experimental findings.

Native graphical capture and agent-initiated capture have
been verified. Combined Codex-to-Polkit execution remains
untested.

## Development

Edit the canonical repository files.
Test changes against the actual environment.
Document observed behaviour, not anticipated results.

## Verified MATE launcher integration

Tested on the reference system with Debian 13, MATE and Codex CLI 0.179.0.

| Launcher | Sandbox | Approval |
|---|---|---|
| Codex (On Request) | workspace-write | on-request |
| Codex (Read Only) | read-only | on-request |

Both application entries and MATE panel copies were updated.

Application entries:
- ~/.local/share/applications/codex-full-access.desktop
- ~/.local/share/applications/codex-readonly.desktop

Panel entries:
- ~/.config/mate/panel2.d/default/launchers/codex-full-access.desktop
- ~/.config/mate/panel2.d/default/launchers/codex-readonly-1.desktop

Original filenames were retained to preserve panel references.

Verified:
- All four launcher names and execution arguments.
- Desktop entry syntax using desktop-file-validate.
- Codex executable availability and version.
- Skill discovery through the canonical repository symlink.
- Discovery of all eight topic guides.

Runtime launching through MATE has not been independently tested.

## Extended development capabilities

The application guide covers native GTK3 applications,
MATE panel applets and hardware-accelerated graphics.

The contribution guide covers upstream Git workflows
and standard Debian package maintenance tools.

Verified on Debian 13:
- Pygame and PyOpenGL hardware-accelerated 3D rendering.
- OpenGL 4.2 on Intel Bay Trail with Mesa.
- SDL2 and LOVE installation.
- Git, GitHub CLI, devscripts, quilt and lintian availability.

Full Debian package builds and LOVE rendering remain untested.

## Automatic skill discovery

Verified with Codex 0.179.0 from the user's home directory,
without explicitly invoking $debian.

The agent selected the Debian skill, resolved apps.md,
verified GTK3 and MatePanelApplet 4.0 imports, and
recommended the existing native applet smoke tests.

An earlier attempt incorrectly inferred applications.md
instead of apps.md. Explicit guide path resolution
instructions were added, and the subsequent test passed.

Successful run: three tool calls, 10,622 reported tokens,
no system modifications.

## Automatic operating-system task routing

For Codex, add the following scoped instruction to
~/.codex/AGENTS.md:

- For tasks concerning the local operating system, desktop,
  themes, icons, windows, panels, applications, packages,
  services or system configuration, read
  ~/.agents/skills/debian/SKILL.md and its relevant guides first.
- Discover the actual desktop and session before selecting
  configuration interfaces. Never assume GNOME or Wayland.
- Follow the Debian skill for native system integration,
  verification and privilege handling.

Verified with an identical desktop theming query before
and after adding the routing instruction.

Before: queried GNOME schemas, reported incorrect settings.
After: loaded SKILL.md and theming.md, identified MATE/X11,
and correctly reported all five independently verified settings.

The agent also disclosed the sandbox-related dconf warning.

Reported token consumption: 5482 before, 7845 after.
This is a single paired experiment, not a statistical benchmark.

### Selective routing verification

A generic Python exponential moving average implementation
request completed without loading the Debian skill or
making any tool calls.

Reported token consumption: 4902.

This negative control demonstrates that the global routing
instruction did not trigger unnecessary skill loading for
the tested ordinary programming task.

## Portable installation verification

Installation and removal were tested using an isolated
temporary directory.

- All ten skill files were accessible through the symlink.
- Removing the symlink preserved the source files.
- No root privileges were required.
- The existing active installation remained unchanged.

This verifies the installation mechanism, not compatibility
with every agent or a fresh Debian installation.

Personal screenshot infrastructure was removed from the
portable skills. Native X11 capture remains supported.
