#!/usr/bin/python3

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("MatePanelApplet", "4.0")

from gi.repository import Gtk, MatePanelApplet

FACTORY = "DebianSkillTestFactory"
APPLET = "DebianSkillTestApplet"


def create_applet(applet, iid, data=None):
    if iid != APPLET:
        return False

    button = Gtk.Button(label="Debian OK")

    def clicked(widget):
        widget.set_label("Clicked OK")
        print("PASS: Applet interaction", flush=True)

    button.connect("clicked", clicked)
    applet.add(button)
    applet.show_all()

    print("PASS: Applet instantiated", flush=True)
    return True


if __name__ == "__main__":
    raise SystemExit(
        MatePanelApplet.Applet.factory_main(
            FACTORY,
            True,
            MatePanelApplet.Applet.__gtype__,
            create_applet,
            None
        )
    )
