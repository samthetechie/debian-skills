# Contributing to Debian Agent Skills

Contributions, experiments, compatibility reports and
constructive criticism are welcome.

## Project philosophy

- Prefer native operating-system interfaces.
- Reuse existing tools before introducing new ones.
- Discover actual system capabilities rather than assume them.
- Keep skills concise and progressively loaded.
- Respect user authorisation and privilege boundaries.
- Verify observable behaviour.

## Reporting an issue

Include relevant information:

- Debian release.
- Desktop environment and session type.
- Agent and version.
- Original natural-language request.
- Expected and observed behaviour.
- Relevant command output or error messages.

Remove credentials and private information before sharing logs.

## Contributing improvements

1. Identify a concrete problem or missing capability.
2. Investigate existing native solutions.
3. Make the smallest effective change.
4. Test against the actual environment.
5. Document verified results and remaining limitations.
6. Submit a focused pull request.

Do not present untested behaviour as verified.

## Compatibility

Debian 13 with MATE on X11 is the initial tested platform.

Support for additional desktops, distributions and agents
should be based on reproducible evidence.

## Security

Do not introduce unnecessary privileged services,
persistent approval rules or authentication bypasses.

Report security vulnerabilities privately rather than
publishing exploitable details in an issue.

## Discussions

Use GitHub Discussions for ideas, experiments, questions,
desktop customisations and examples of useful agent workflows.
