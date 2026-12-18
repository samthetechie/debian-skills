# Debian Agent Skills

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

Actual graphical capture and combined Codex-to-Polkit
execution remain to be verified during practical use.

## Development

Edit the canonical repository files.
Test changes against the actual environment.
Document observed behaviour, not anticipated results.

## Verified MATE launcher integration

Tested on Positron with Debian 13, MATE and Codex CLI 0.179.0.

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
