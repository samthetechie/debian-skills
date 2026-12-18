# Debian desktop capture

Discover the actual graphical session and existing
capture tools before selecting an implementation.

The reference environment uses MATE on X11.

## Existing infrastructure

Inspect existing screenshot scripts, launchers and
services before introducing new capture mechanisms.

Reuse existing capture infrastructure when suitable.

## Screenshots

Discover installed tools:
- mate-screenshot
- scrot
- import
- flameshot

Inspect installed command help for supported options.
Distinguish full-screen, window and region capture.

Do not capture screen contents without authorisation.

## Window inspection

On X11, discover available tools:
- xprop
- xwininfo
- wmctrl
- xdotool
- xrandr

Prefer read-only window inspection over simulated input.
Distinguish window metadata from actual visual content.

## Clipboard

Discover xclip and xsel on X11.
Distinguish PRIMARY and CLIPBOARD selections.

Do not read clipboard contents unnecessarily.
Preserve existing clipboard contents unless replacement
is explicitly requested.

## Screen recording

Discover existing recording tools.
Inspect FFmpeg capture capabilities when installed.
Determine display geometry and capture requirements.

Do not start recordings without authorisation.

## Verification

Distinguish installed tools from usable tools.
Graphical session access may be restricted by sandboxing.

Verify captured files exist, are nonempty and have
the expected format and dimensions.

For visual verification, inspect the actual captured
image when supported. File existence alone does not
establish visual correctness.

Follow desktop.md and system.md for sandbox limitations.
Do not bypass graphical access restrictions automatically.

## References

- man mate-screenshot
- man xprop
- man xwininfo
- man xrandr
- man xclip
- man ffmpeg

## Privilege authorisation

Follow privileges.md when sandbox restrictions prevent
required operations.

Prefer narrowly scoped, explicitly approved native
execution over indirect or incomplete measurements.

Do not confuse sandbox restrictions with a need for root.

## Verified native X11 window capture

A GTK3 test application obtained its X11 window identifier
using window.get_window().get_xid() with GdkX11 available.

The following native command successfully captured the window:

    import -window WINDOW_ID OUTPUT.png

The resulting PNG was 360 x 180 pixels, 8-bit RGB.

This verifies direct native window capture using installed tools.


## Verified agent-initiated window capture

The native GTK3 capture regression test also passed when
invoked by Codex after command-specific host execution approval.

Output: /tmp/debian-gtk3-capture.png

No additional capture service or root privileges were required.
Image generation was verified; automated visual assessment
was not performed.
