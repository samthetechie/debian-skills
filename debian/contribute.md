# Upstream contribution

Follow the target project's existing contribution conventions.
Do not impose a new workflow on an established project.

## General workflow

- Inspect README, CONTRIBUTING, AGENTS.md and licence.
- Inspect existing build, test and CI configuration.
- Reproduce the problem before modifying code.
- Make the smallest effective change.
- Run existing tests and inspect the resulting diff.
- Report verification evidence and remaining limitations.
- Obtain authorisation before publishing or submitting changes.

## Native tooling

Available on the verified Debian 13 development environment:
- Git 2.47.3
- GitHub CLI 2.46.0
- curl, diff, patch, make

Check authentication only when remote operations require it.
Preserve existing Git configuration and credentials.

## Debian packaging

Available tools:
- dpkg-buildpackage
- lintian
- devscripts 2.25.15+deb13u1 (debuild, dch)
- quilt 0.68

Inspect debian/control, debian/rules, debian/changelog,
debian/source/format and debian/patches where present.

Preserve the package's existing patch management workflow.
Do not assume every package uses quilt.

Install additional build dependencies only when required.
Use isolated build environments when justified.

## References

- https://www.debian.org/doc/debian-policy/
- https://www.debian.org/doc/manuals/developers-reference/
- https://www.debian.org/doc/manuals/debmake-doc/
- https://cli.github.com/manual/
