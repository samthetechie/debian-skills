#!/bin/bash
set -eu

cd "$(dirname "$(realpath "$0")")/.."

dir=$(mktemp -d /tmp/debian-custom-theme.XXXXXX)
theme="$dir/themes/DebianSkillTest/gtk-3.0"

mkdir -p "$theme"

cat > "$theme/gtk.css" <<'CSS'
window {
    background-color: #243b53;
    color: #ffffff;
}

label {
    color: #ffffff;
}

button {
    background-image: none;
    background-color: #486581;
    color: #ffffff;
}
CSS

before=$(gsettings get org.mate.interface gtk-theme)

XDG_DATA_HOME="$dir" \
GTK_THEME=DebianSkillTest \
GTK_TEST_CAPTURE="$dir/capture.png" \
    timeout 15s /usr/bin/python3 tests/gtk3-smoke.py

pixel=$(convert "$dir/capture.png" \
    -format '%[pixel:p{10,10}]' info:)

echo "Expected: srgb(36,59,83)"
echo "Measured: $pixel"

test "$pixel" = 'srgb(36,59,83)'
test "$before" = "$(gsettings get org.mate.interface gtk-theme)"

echo "PASS: Custom GTK3 stylesheet applied"
echo "PASS: Persistent desktop configuration unchanged"
echo "Test artifacts: $dir"
