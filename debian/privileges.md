# Debian privilege management

Follow the principle of least privilege.
Use native Codex approval and Linux authentication mechanisms.

## Execution boundaries

Distinguish two independent permission boundaries:
- Agent sandbox restrictions.
- Linux user and root privileges.

A sandbox restriction does not imply root privileges
are required.

## Sandbox authorisation

For interactive Codex desktop administration, use:

    codex --sandbox workspace-write --ask-for-approval on-request

For inspection-only sessions, prefer:

    codex --sandbox read-only --ask-for-approval on-request

When sandbox restrictions prevent a required operation,
request one-time approval for the specific command.

Explain the command, purpose and required access.
Prefer individual commands over broad shell invocations.

Do not create persistent approval rules automatically.
Do not disable sandboxing for the entire session.

## Linux privilege authorisation

Run commands as the current user whenever possible.

Examples requiring host access but not normally root:
- systemctl --user
- systemctl is-active
- ip link show
- GSettings desktop configuration

For operations genuinely requiring root:
- Use sudo when interactive terminal authentication
  is available.
- Prefer pkexec with the existing graphical Polkit
  authentication agent for non-interactive agents.

Example:

    pkexec /usr/bin/apt-get install PACKAGE

Inspect and simulate package transactions first.

Never request passwords through model input.
Never store, intercept or automate password entry.
Never modify sudoers or Polkit rules merely to avoid
authentication prompts.

Do not elevate an entire agent or shell when a single
command requires elevation.

## Verified reference environment

The reference system, Debian 13.8, MATE, Codex 0.171.0.

Verified:
- /usr/bin/pkexec is installed.
- MATE Polkit authentication agent is running.
- Native pkexec /usr/bin/id returned uid=0.
- Codex on-request presented a command-specific
  approval dialogue following system bus access denial.

The combined Codex-to-pkexec execution path has not
yet been independently verified.

## Failure handling

If approval or authentication is denied, stop the
affected operation.

Do not circumvent the denial through another mechanism.

Verify the actual result after authorised execution.

## Verified graphical session authorisation

Codex 0.179.0, workspace-write, on-request approval:

    timeout 15s /usr/bin/python3 tests/gtk3-smoke.py

Initial sandbox execution failed GTK initialisation.
One-time approval of the exact command enabled successful
host graphical execution, widget interaction and X11 capture.

No root privileges were required.

Do not attempt to resolve graphical sandbox restrictions
by changing X11 access controls, filesystem permissions
or elevating the application to root.

## Recovering from sandbox restrictions

A sandbox restriction does not establish that a native
operating system capability is unavailable.

When a required native command fails because the sandbox
blocks access to the live desktop or user session:

1. Identify the specific blocked operation.
2. Request scoped host execution using on-request approval.
3. Execute the command outside the sandbox if approved.
4. Check its exit status, output and stderr.
5. Continue the authorised task using the verified result.

Do not merely report the sandbox restriction and abandon
the task while scoped approval remains available.

Explicitly approved host execution is the intended
authorisation mechanism, not an unauthorised bypass.

Verified with Codex 0.179.0 on Debian 13:
- A sandboxed MATE dconf operation was reported blocked.
- A subsequent explicitly approved host execution of
  dconf dump /org/mate/panel/ succeeded with exit code 0
  and no reported stderr warnings.

If approval is denied or host execution still fails,
report the specific remaining blocker. Do not broaden
permissions automatically.
