# Development and verification record

Native desktop and system administration skills for
coding agents on Debian Linux.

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

## Reversible desktop manipulation and executable resources

Verified on Debian 13, MATE panel 1.27.1-4.1,
X11 and Codex CLI 0.179.0.

### Native configuration

- dconf load merges configuration rather than replacing it.
- Isolated reset/load restored the original stored configuration.
- Live panel size changed from 24 to 40 and back to 24.
- X11 geometry confirmed the corresponding graphical changes.
- Native and programmatic launcher creation and removal worked.
- Both persistent configuration stores were restored exactly
  in content comparisons.
- No panel or desktop restart was required.

### Executable implementation

Resource: debian/scripts/mate-panel-launcher.py

Verified:
- Syntax, dependencies and CLI argument parsing.
- Read-only inspection.
- Automatic unused object allocation.
- Desktop entry generation and validation.
- Native registration and removal.
- Preservation of unrelated configuration.
- Exact restoration of configuration and file contents.
- Invalid Exec field code rejection and automatic file cleanup.

### Agent integration experiment

Documentation-only execution repeatedly failed despite
successful manual verification of the native interfaces.

Observed blockers included incorrect assumptions about
graphical automation, sandbox restrictions and backup
creation, followed by an unsuccessful creation operation.

After introducing the executable resource, a fresh Codex
session received the original natural-language task without
explicit instructions to use the script.

Codex independently selected the executable, obtained host
approval, captured a baseline, created the launcher and
waited for human confirmation.

Functional execution, removal and restoration were reported
successful by the operator.

The creation phase took 47 seconds and reported 178.8k
cumulative tokens, 86% cached. The previous unsuccessful
session accumulated 529.8k tokens, 93% cached.

These are individual observations, not a controlled benchmark.

### Architectural conclusion

Use executable resources for repeatable operations where
procedural reconstruction has demonstrated poor reliability.
Retain native interface documentation for inspection,
adaptation and troubleshooting.

The agent interprets intent and obtains authority.
Verified deterministic code performs the operation.

### Remaining limitations

Concurrent modifications, abrupt termination and failures
during intermediate GSettings writes remain unverified.
The implementation is not a transactional configuration
manager. File comparisons establish content equivalence,
not complete filesystem metadata equivalence.

## Managed post-mortem diagnosis

Verified native systemd-coredump collection, discovery,
compressed storage, private export and source-level GDB
analysis on Debian 13.

A fresh interactive Codex 0.179.0 session was asked to
diagnose the controlled application crash without rerunning
the application or modifying the system.

The agent completed the diagnosis in 30 seconds.

Results matched the independently established ground truth:
- SIGSEGV, SEGV_MAPERR, fault address zero.
- Null-pointer dereference at crash.c:5.
- All three application stack frames correctly identified.
- Originating null-pointer assignment correctly identified.
- Immediate fault distinguished from originating cause.

The agent reported no application rerun, source modification
or system configuration changes, and that raw core data
remained local.

The final response was inspected, but the complete tool
trace was not independently audited.

Reported token consumption: 111.8k total, 87% cached input.

Native diagnostic tools and skill guidance were sufficient
for this experiment. No custom diagnostic executable was
required.

This is a successful individual integration experiment,
not a statistical reliability benchmark.

## Native crash notification and agent handoff

Verified on Debian 13 with MATE 1.26.1, systemd 257.13,
Python 3.13 and Codex CLI 0.179.0.

A controlled application crash generated a managed core record.
The live journal subscription detected the event, displayed a
native actionable notification and opened interactive Codex
after the operator selected Diagnose.

Codex correlated the crash identity and correctly diagnosed a
NULL pointer dereference using GDB. Diagnostic runtime was
2 minutes 14 seconds.

An exported core initially had mode 0664 inside a mode 0700
directory. Its permissions were corrected to 0600 and explicit
private-export instructions were added to the generated prompt.

A synthetic journal event was rejected by the trusted collector
executable filter. Six genuine crash records had six unique
identities; no duplicate suppression cache was introduced.

A controlled concurrency experiment accepted four outstanding
notifications, suppressed 996 additional submissions and recovered
all four capacity slots. Worker success, failure and cancellation
paths were tested.

Executable discovery passed normal PATH, restricted PATH and
missing-executable tests. Single-instance locking and lock recovery
were verified interactively.

The XDG autostart entry passed desktop-file-validate and was
activated successfully using gio launch. A fresh ten-second
journal subscription produced no historical records.

Measured idle resource consumption after 172 seconds:

- Combined RSS: 44.1 MiB.
- Combined PSS: 25.8 MiB.
- Combined private memory: 23.4 MiB.
- Combined lifetime-average CPU: approximately 0.2%.

Both processes were sleeping at measurement time.

Actual login/logout behaviour, automatic failure recovery and
complete crash-storm behaviour remain unverified.

### Listener termination and recovery

The desktop-launched listener was terminated using SIGTERM
while idle. Both the Python adapter and its journalctl child
had exited within one second.

Relaunching the existing XDG autostart entry using gio launch
successfully created a new listener and journal subscription.

A subsequent foreground invocation correctly reported that
the listener was already running and exited.

The hypothesised orphan-process failure was not reproduced.
No implementation changes were justified by this experiment.

Termination during an active notification, the underlying
child termination mechanism and normal graphical session
logout remain unverified.
