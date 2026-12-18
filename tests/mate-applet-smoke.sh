#!/bin/bash
set -eu

cd "$(dirname "$0")/.."

dir=$(mktemp -d /tmp/debian-applet-test.XXXXXX)
factory=DebianSkillTestFactory
iid="$factory::DebianSkillTestApplet"
name="org.mate.panel.applet.$factory"
prefs="/org/mate/panel/debian-skill-test-$$/"

cat > "$dir/debian-test.mate-panel-applet" <<EOF
[Applet Factory]
Id=$factory
InProcess=false
Location=$PWD/tests/mate-applet-smoke.py
Name=Debian Test Factory
Description=Native Python applet verification

[DebianSkillTestApplet]
Name=Debian Test
Description=Interactive GTK3 test applet
Icon=utilities-terminal
EOF

timeout 30s /usr/bin/python3 -B tests/mate-applet-smoke.py \
    > "$dir/factory.log" 2>&1 &
pid=$!

cleanup() {
    kill "$pid" 2>/dev/null || true
    wait "$pid" 2>/dev/null || true
    printf '\n--- Factory log ---\n'
    cat "$dir/factory.log"
    printf '\n--- Container log ---\n'
    cat "$dir/container.log" 2>/dev/null || true
    dconf reset -f "$prefs"
    rm -rf "$dir"
}

trap cleanup EXIT

ready=false

for attempt in $(seq 1 40); do
    if busctl --user --no-pager list |
        awk -v name="$name" '$1 == name {found=1} END {exit !found}'
    then
        ready=true
        break
    fi
    sleep 0.25
done

test "$ready" = true
echo "PASS: Factory registered"

MATE_PANEL_APPLETS_DIR="$dir" \
    timeout 20s mate-panel-test-applets \
    --iid="$iid" \
    --prefs-path="$prefs" \
    --size=medium \
    --orient=top \
    > "$dir/container.log" 2>&1 &
container_pid=$!

echo "Click the test applet button."

while kill -0 "$container_pid" 2>/dev/null; do
    if grep -Fq 'PASS: Applet interaction' "$dir/factory.log"; then
        break
    fi
    sleep 0.1
done

kill "$container_pid" 2>/dev/null || true
wait "$container_pid" 2>/dev/null || true

grep -Fq 'PASS: Applet instantiated' "$dir/factory.log"
echo "PASS: Native applet instantiation"

grep -Fq 'PASS: Applet interaction' "$dir/factory.log"
echo "PASS: Native applet interaction"

if grep -E 'CRITICAL|WARNING|Traceback' \
    "$dir/factory.log" "$dir/container.log"
then
    echo "FAIL: Runtime diagnostics detected"
    exit 1
fi

echo "PASS: No runtime warnings"
