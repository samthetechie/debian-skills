#!/usr/bin/python3
"""Manage panel-owned MATE launchers using native GSettings."""

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

from gi.repository import Gio, GLib

ROOT = "/org/mate/panel/objects/"
DIRECTORY = Path.home() / ".config/mate/panel2.d/default/launchers"
PANEL = Gio.Settings.new("org.mate.panel")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def dump(object_id):
    return subprocess.check_output(
        ["dconf", "dump", ROOT + object_id + "/"],
        text=True,
    )


def object_settings(object_id):
    require(
        re.fullmatch(r"object-\d+", object_id),
        "Invalid object identifier",
    )
    return Gio.Settings.new_with_path(
        "org.mate.panel.object", ROOT + object_id + "/"
    )


def registered():
    return PANEL.get_strv("object-id-list")


def register(object_id):
    ids = registered()
    require(object_id not in ids, "Object already registered")
    require(
        PANEL.set_strv("object-id-list", ids + [object_id]),
        "Registration failed",
    )
    Gio.Settings.sync()
    require(object_id in registered(), "Registration not confirmed")


def unregister(object_id):
    ids = registered()
    require(object_id in ids, "Object not registered")
    require(
        PANEL.set_strv(
            "object-id-list",
            [i for i in ids if i != object_id],
        ),
        "Unregistration failed",
    )
    Gio.Settings.sync()


def inspect(object_id):
    settings = object_settings(object_id)
    return {
        "id": object_id,
        "registered": object_id in registered(),
        "type": settings.get_string("object-type"),
        "launcher": settings.get_string("launcher-location"),
        "panel": settings.get_string("toplevel-id"),
        "position": settings.get_int("position"),
        "stored": dump(object_id),
    }


def wait_removed(object_id, path):
    deadline = time.monotonic() + 5

    while time.monotonic() < deadline:
        if (
            object_id not in registered()
            and not dump(object_id)
            and not path.exists()
        ):
            return
        time.sleep(0.1)

    raise RuntimeError("Native cleanup not confirmed")


def create(args):
    require(DIRECTORY.is_dir(), "Launcher directory missing")
    require(
        args.panel in PANEL.get_strv("toplevel-id-list"),
        "Unknown panel",
    )
    require(args.position >= 0, "Invalid position")
    require(PANEL.is_writable("object-id-list"), "Panel is not writable")

    for index in range(10000):
        object_id = f"object-{index}"
        if object_id not in registered() and not dump(object_id):
            break
    else:
        raise RuntimeError("No unused object identifier found")

    filename = f"debian-skills-{object_id}.desktop"
    path = DIRECTORY / filename
    settings = object_settings(object_id)

    entry = GLib.KeyFile()
    entry.set_string("Desktop Entry", "Type", "Application")
    entry.set_string("Desktop Entry", "Name", args.name)
    entry.set_string("Desktop Entry", "Exec", args.command)
    entry.set_string("Desktop Entry", "Icon", args.icon)
    entry.set_boolean("Desktop Entry", "Terminal", False)

    created = False
    configured = False

    try:
        with path.open("x") as handle:
            created = True
            handle.write(entry.to_data()[0])

        subprocess.run(
            ["desktop-file-validate", str(path)],
            check=True,
        )

        configured = True

        for key, value in (
            ("object-type", GLib.Variant("s", "launcher")),
            ("launcher-location", GLib.Variant("s", filename)),
            ("position", GLib.Variant("i", args.position)),
            ("toplevel-id", GLib.Variant("s", args.panel)),
        ):
            require(settings.set_value(key, value), f"Failed: {key}")

        Gio.Settings.sync()
        register(object_id)

        print(json.dumps(inspect(object_id), indent=2))

    except BaseException:
        if object_id in registered():
            unregister(object_id)
            wait_removed(object_id, path)
        else:
            if configured:
                subprocess.run(
                    ["dconf", "reset", "-f", ROOT + object_id + "/"],
                    check=True,
                )
            if created:
                path.unlink(missing_ok=True)
        raise


def remove(object_id):
    state = inspect(object_id)
    require(state["registered"], "Object not registered")
    require(state["type"] == "launcher", "Not a launcher")

    expected = f"debian-skills-{object_id}.desktop"
    require(
        state["launcher"] == expected,
        "Refusing to remove a launcher not owned by this script",
    )

    path = DIRECTORY / expected
    unregister(object_id)
    wait_removed(object_id, path)
    print(f"Removed {object_id}; native cleanup verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)

    new = commands.add_parser("create")
    new.add_argument("--name", required=True)
    new.add_argument("--command", required=True)
    new.add_argument("--panel", required=True)
    new.add_argument("--position", type=int, required=True)
    new.add_argument("--icon", default="dialog-information")

    for action in ("inspect", "remove"):
        commands.add_parser(action).add_argument("id")

    args = parser.parse_args()

    if args.action == "create":
        create(args)
    elif args.action == "inspect":
        print(json.dumps(inspect(args.id), indent=2))
    else:
        remove(args.id)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
