# Debian system administration

Use native Debian and Linux administration interfaces.
Discover actual system state before recommending changes.

## Distribution and hardware

- /etc/os-release: distribution and release.
- uname: running kernel and architecture.
- lscpu: processor topology.
- free: memory availability.
- lsblk: block devices.
- findmnt: mounted filesystems.
- df: filesystem capacity.

Query only information relevant to the task.

## Packages

- dpkg-query: installed package state.
- apt-cache policy: installed and candidate versions.
- apt-cache show: package metadata.
- dpkg -S: package ownership of installed files.
- apt-mark showhold: held packages.
- apt-get -s: simulate package transactions.

Inspect existing APT sources and pinning when relevant.
Distinguish installed versions from cached repository metadata.
Do not refresh package indexes or install packages
during read-only inspection.

Review simulated transactions before package changes.
Do not introduce third-party repositories unnecessarily.

## Services

Use systemd interfaces:
- systemctl status
- systemctl show
- systemctl cat
- systemctl is-active
- systemctl is-enabled

Distinguish system services from systemctl --user services.
Inspect unit definitions and drop-ins before modification.
Prefer supported overrides to editing vendor unit files.

## Diagnostics

- journalctl: bounded service and system logs.
- journalctl -k: kernel messages.
- systemctl --failed: failed units.
- ps: process inspection.
- ss: sockets and listening services.

Use explicit time ranges, unit filters and line limits.
Distinguish permission failures from service failures.
Run independent diagnostics independently; do not chain with &&.
Preserve individual command exit statuses and errors.
Distinguish command success from visibility of host state.

## Native crash and failure diagnosis

Distinguish process exit, signal termination, startup failure,
blocked execution and resource exhaustion.

### Service failures

Inspect systemctl status, show and cat. Relevant properties
include Result, ExecMainCode, ExecMainStatus and InvocationID.
For forking services, successful ExecStart does not establish
successful daemon initialisation.

Use bounded journal queries. If journal access is restricted,
inspect application-specific logs before requesting elevation.

### Native crashes

Inspect core dump policy:
- ulimit -c
- /proc/sys/kernel/core_pattern
- /proc/sys/kernel/core_uses_pid

Discover coredumpctl before relying on it.
Use GDB for reproducible native crashes when available.
Disable unnecessary debuginfod downloads during local tests.

Verified: GDB intercepted SIGSEGV and produced a native
backtrace for a disposable Python ctypes process.
GDB's exit status is not the inferior process exit status.

### Blocked processes

Inspect process state, wait channel and file descriptors:
- ps -o pid,ppid,stat,wchan:32,etime,pcpu,comm -p PID
- /proc/PID/wchan
- /proc/PID/fd/

Distinguish lifetime CPU averages from interval utilisation.
Prefer non-invasive inspection before attaching a debugger.

Verified: a disposable Python process blocked on a pipe
was identified through its wait channel and file descriptors.

### Controlled diagnostic tests

Use disposable processes and transient user services.
Preserve existing service configuration and failure evidence.
Clean up only test processes and test-specific failed units.

Verified: a transient user service exiting with status 42
reported Result=exit-code and ExecMainStatus=42, with
corresponding journal evidence.

## Networking

- ip: interfaces, addresses and routes.
- nmcli: NetworkManager state and connections.
- ss: sockets.
- getent hosts: system name resolution.

Discover the active network management implementation.
Do not restart networking during remote sessions
without explicit authorisation and a recovery path.

## Audio and Bluetooth

Discover the active audio stack.
Use wpctl for PipeWire/WirePlumber when available.
Use bluetoothctl and systemctl for Bluetooth inspection.

Preserve existing device-specific scripts and services.

## Verification

Record relevant state before modification.
Respect privilege and sandbox boundaries.
Never assume sudo is necessary for inspection.
Verify actual behaviour, not merely command exit status.

## References

- https://www.debian.org/doc/
- https://www.debian.org/doc/manuals/debian-reference/
- man apt-get
- man dpkg-query
- man systemctl
- man journalctl
- man nmcli

## Verified Codex sandbox behaviour

Reference environment:
- the reference system, Debian 13.8, MATE, X11.
- Codex 0.171.0.
- Kernel 6.12.74+deb13+1-amd64.
- Tested 2026-12-18.

### Native baseline

systemctl is-active bluetooth:
- Returned active.

ip -brief link show up:
- Successfully reported host network interfaces.
- enp3s0 operationally up.

### Read-only sandbox

Verified working:
- uname -r
- dpkg-query
- apt-cache policy

Verified blocked:
- systemctl is-active bluetooth
  System bus access denied; exit status 1.
- ip -brief link show up
  Netlink socket access denied; exit status 1.

Verified restricted visibility:
- pgrep -a -x bluetoothd
  No matching process; exit status 1.
  Native systemd reported Bluetooth active.
  Do not infer daemon absence from sandbox process visibility.
- cat /proc/net/dev
  Returned only loopback, despite native host interfaces.
  Do not use this as a host network inventory.

Verified useful alternative:
- grep -H . /sys/class/net/*/operstate
  Returned five host interface names and operational states.
  enp3s0 reported up, consistent with the native baseline.
  This provides operational state, not complete network
  configuration or connectivity verification.

### Workspace-write sandbox

Both systemd bus access and netlink socket access remained
blocked with Operation not permitted.

Workspace-write alone does not resolve these restrictions.

### Operating policy

- Treat sandbox restrictions as measurement limitations.
- Do not interpret permission errors as system failures.
- Do not assume procfs represents the host namespace.
- Use sysfs for interface operational state where sufficient.
- Do not retry identical blocked commands.
- Do not escalate privileges or disable sandboxing automatically.
- Request targeted native measurements when authoritative
  host state is required and unavailable inside the sandbox.

The precise namespace and sandbox implementation mechanisms
have not been independently verified.

## Verified user bus restriction

Codex 0.171.0, read-only sandbox:
- systemctl --user list-units: blocked.
- systemctl --user list-timers: blocked.
- systemctl --user is-enabled: blocked.

All reported Operation not permitted.

Stop further queries requiring the same inaccessible
bus after the first confirmed permission failure.
Static unit files remain readable.

## Privilege authorisation

Follow privileges.md when sandbox restrictions prevent
required operations.

Prefer narrowly scoped, explicitly approved native
execution over indirect or incomplete measurements.

Do not confuse sandbox restrictions with a need for root.

### Establish operational intent before repair

A failed service does not automatically justify repair.
Establish whether the user actually requires the service
before installing dependencies, changing configuration
or restoring operation.

Verified case study: Suricata 7.0.10 on Debian 13.

- Identified a failed forking service.
- Distinguished successful ExecStart from daemon failure.
- Recovered diagnostic evidence from application logs
  despite restricted system journal visibility.
- Correlated a nonexistent capture interface with
  kernel interface state and routing information.
- Identified missing detection rules independently.
- Installed the native rule updater through Polkit.
- Successfully generated and validated 53748 enabled rules.
- Backed up configuration and corrected the capture interface.
- Observed successful service startup.

Full packet processing and steady-state resource consumption
were not verified. Systemd active state alone does not
establish application readiness.

Do not confuse restoring functionality with establishing
that the functionality is desirable.

### Measure operational cost before retaining a service

Use systemd cgroup accounting for service resource usage.
Resolve the MainPID rather than assuming the executable
name matches the process name.

Distinguish startup CPU consumption from steady-state
CPU utilisation using interval-based measurements.

Verified Suricata case on the reference system:
- Engine readiness required approximately 145 seconds.
- 53748 rules loaded successfully.
- Live packet capture confirmed.
- Light-traffic CPU usage: 1.1% of one logical CPU.
- Cgroup memory consumption: approximately 537 MiB.
- Stopping the service recovered 539 MiB available RAM.
- Available memory increased from 2286 to 2825 MiB.
- No immediate memory pressure in either state.

Use reversible stop/start experiments to measure overhead.
Do not equate occupied swap with active memory pressure.
Do not infer heavy-load performance from idle measurements.
Disable automatic startup only with user authorisation.

### Diagnostic output integrity

When batching independent diagnostic commands:

- Label each command's output explicitly.
- Preserve individual exit statuses.
- Bound verbose output at its source.
- Prioritise evidence required for the requested diagnosis.
- Do not interpret missing or truncated output as success.
- Repeat only the specific check whose evidence is missing.

An integrated read-only workstation audit verified native
diagnostics, scoped host approval, prioritised reporting
and respect for operational intent.

Service-health evidence was incomplete because the approved
batched command's output was not fully visible. The agent
correctly reported this limitation rather than claiming
that all services were healthy.

## Post-mortem crash diagnosis

A terminated process can be investigated using a retained
core dump and its matching executable. A live debugger
attachment is not required.

### Discover the capture mechanism

    cat /proc/sys/kernel/core_pattern
    cat /proc/sys/kernel/core_uses_pid
    cat /proc/sys/fs/suid_dumpable
    ulimit -Sc
    ulimit -Hc
    command -v coredumpctl

Distinguish conventional core files from piped core handlers.
Do not assume systemd-coredump is installed.

With core_pattern=core and core_uses_pid=1, conventional
core files are named core.PID in the process working directory,
subject to kernel capture conditions and resource limits.

Enable capture for a specific test process using a subshell:

    (ulimit -c unlimited; ./program)

This does not change the parent shell's resource limit.
Do not change global capture policy merely to diagnose
a controlled test process.

### Analyse an existing core

Identify the file format and matching executable first.

    file "$CORE"

For trusted local executables and core files:

    DEBUGINFOD_URLS="" gdb -nx -nh -batch \
        -iex 'set debuginfod enabled off' \
        -iex 'set auto-load off' \
        -ex 'info threads' \
        -ex 'thread apply all bt' \
        -ex 'frame 0' \
        -ex 'list' \
        -ex 'info args' \
        -ex 'x/i $pc' \
        "$EXE" "$CORE"

Inspect additional frames, local variables, registers
and signal information when relevant:

    frame 1
    info locals
    info registers
    p $_siginfo

Use architecture-specific register names only after
identifying the architecture and faulting instruction.

The core-loading output identifies the termination signal.
The info program command may report that the program is
not running; this is normal for post-mortem analysis.

Preserve the matching executable and relevant libraries.
Missing symbols, optimisation, binary mismatches and
incomplete dumps can limit diagnostic accuracy.

### Verified conventional capture

Debian 13, GCC 14.2.0, GDB 16.3, x86-64.

A controlled C program compiled with -g3 -O0 and
-fno-omit-frame-pointer dereferenced a null pointer.

The process exited with status 139 and produced a
292 KiB logical-size ELF core file with permissions 0600.
The parent shell's core limit remained zero.

GDB reconstructed all three source-level stack frames,
the null argument, the caller's local variable, the
faulting instruction, register state and signal metadata.

SIGSEGV, SEGV_MAPERR and fault address zero agreed with
the source-level diagnosis.

No additional packages, root privileges or persistent
system configuration changes were required.

### Privacy and storage

Core dumps may contain credentials, tokens, private data
and arbitrary process memory.

Keep raw dumps local. Inspect only relevant diagnostic
information and avoid exposing unnecessary memory contents
to remote agents or services.

Full backtraces with local variables may expose secrets.
Prefer ordinary backtraces initially for real applications.

Inspect logical size, allocated disk usage, permissions
and retention policy. Delete temporary diagnostic artifacts
when no longer required and authorised to do so.

### Managed crash collection

Debian provides systemd-coredump and coredumpctl through
the optional systemd-coredump package.

Inspect the package transaction and existing capture policy
before installation. Installation changes system-wide kernel
capture settings and login resource-limit policy.

    apt-get -s install --no-install-recommends systemd-coredump

Verify runtime configuration and collector availability:

    cat /proc/sys/kernel/core_pattern
    cat /proc/sys/kernel/core_pipe_limit
    cat /proc/sys/fs/suid_dumpable
    systemctl status systemd-coredump.socket
    systemd-analyze cat-config systemd/coredump.conf

Discover and inspect existing crashes:

    coredumpctl --no-pager list
    coredumpctl --no-pager info PID

Identify the correct crash using executable, PID, timestamp
and boot identity. Do not assume a PID is globally unique.

Ordinary users may inspect their own crash records without
access to the complete system journal. Journal permission
warnings do not necessarily indicate capture failure.

Collection is asynchronous. Inspect processing state before
repeating a crash that is not immediately visible.

The automatic stack trace may lack application symbols.
Retrieve the core and analyse it with the matching executable
using GDB when deeper diagnosis is required.

Export into a private directory with restrictive permissions.
An exported core was observed with mode 0664 under the
normal shell umask; do not assume owner-only permissions.

### Verified managed capture

Debian 13, systemd-coredump 257.13-1~deb13u1.

Installation required one package and 268 kB of additional
installed storage, without dependency upgrades or removals.

The same controlled executable used for conventional capture
produced a managed SIGSEGV record visible to its owner.

The compressed stored core was reported as 17.8 KiB.
The exported ELF core was 299008 bytes.

GDB reconstructed all application stack frames, source
locations, local variables, registers and signal information.

No elevated privileges were required for retrieval or analysis
of the user's own crash.

### Managed capture policy

Inspect the installed version's documentation and configuration.
The tested package defaults included external compressed storage,
32 GiB individual dump limits, aggregate cleanup thresholds
and age-based cleanup through systemd-tmpfiles.

On the reference system the aggregate cleanup threshold was
4 GiB, the free-space threshold was 4 GiB, and the configured
age-based retention was two weeks.

These thresholds are not hard quotas. Actual expiry and
storage-pressure eviction were not tested.

Installation changed fs.suid_dumpable from 0 to 2.
The reference system preserved its original policy using a
local sysctl drop-in setting fs.suid_dumpable=0.

Do not apply this policy universally without inspecting
the user's requirements and existing configuration.

Package removal does not necessarily restore every runtime
kernel parameter. Capture the original settings before
installation and verify restoration when removing the collector.

### Private managed core export

Verified owner-only export using a private temporary directory
and restrictive umask:

    (
        set -e
        umask 077
        CORE_DIR=$(mktemp -d)
        coredumpctl --output="$CORE_DIR/core" dump "$PID"
        stat -c '%a %s %n' "$CORE_DIR" "$CORE_DIR/core"
    )

The directory had mode 0700 and the exported core mode 0600.
Binary comparison confirmed identical contents to the earlier
export made using the normal shell umask.

Use a fresh destination to avoid inheriting permissions
from an existing file.
