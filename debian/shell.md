# Debian shell integration

Discover the actual shell and terminal environment.

The reference environment uses Zsh with MATE on Debian 13.
Prefer existing Zsh conventions for interactive shell integration.
Preserve Bash scripts and their explicit shebangs.

## Discovery

- Login shell: getent passwd "$(id -un)"
- Configured shell: printf '%s\n' "$SHELL"
- Current shell: ps -p $$ -o comm=
- Command resolution: command -v, type
- Executable search path: PATH
- Deduplicate PATH entries for reporting while preserving order.
- Do not modify PATH merely because duplicates exist.

Distinguish login, interactive and non-interactive shells.
Do not infer the user's interactive shell from the agent's
command execution shell.

## Configuration

Bash:
- ~/.bashrc
- ~/.bash_profile
- ~/.profile

Zsh:
- ${ZDOTDIR:-$HOME}/.zshrc
- ${ZDOTDIR:-$HOME}/.zprofile
- ${ZDOTDIR:-$HOME}/.zshenv
- ${ZDOTDIR:-$HOME}/.zlogin

Inspect existing configuration and sourced files.
Preserve aliases, functions, plugins and PATH.
Reuse existing shell frameworks and executable directories.

## Scripts

- Use explicit interpreter shebangs.
- Preserve executable permissions.
- Prefer small patches to working scripts.
- Validate syntax with bash -n or zsh -n.
- Test changes in an isolated shell where practical.

## Terminal

Discover installed org.mate.terminal schemas and profiles.
Follow desktop.md for dconf sandbox compatibility.

## Inspection

Inspect only relevant configuration.
Do not dump complete shell configuration or environment.
Avoid exposing credentials and tokens.
Batch related queries and keep output bounded.

## References

- man bash
- man zsh
- man environ
- man mate-terminal

## Zsh glob handling

Verified on the reference system: unmatched filename globs abort
commands with "no matches found".

For optional file collections, use find with quoted
patterns or Zsh's local null-glob qualifier (N).
Do not change global shell options to work around
an individual inspection command.
