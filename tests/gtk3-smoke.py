import gi
import os
import subprocess
from pathlib import Path

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GLib

window = Gtk.Window(title="Debian GTK3 Verification")
window.set_default_size(360, 180)
window.set_border_width(20)
window.connect("destroy", Gtk.main_quit)

box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
window.add(box)

label = Gtk.Label(label="Native GTK3 application")
box.pack_start(label, True, True, 0)

button = Gtk.Button(label="Test interaction")
box.pack_start(button, False, False, 0)

def clicked(widget):
    label.set_text("Interaction successful")
    print("PASS: Button callback", flush=True)

button.connect("clicked", clicked)

def verify():
    button.clicked()
    assert label.get_text() == "Interaction successful"
    print("PASS: Widget state", flush=True)
    return False

def capture():
    try:
        from gi.repository import GdkX11
        xid = window.get_window().get_xid()
        output = Path(os.environ.get("GTK_TEST_CAPTURE", "/tmp/debian-gtk3-capture.png"))
        subprocess.run(
            ["import", "-window", str(xid), str(output)],
            check=True, timeout=5
        )
        print(f"PASS: Window capture: {output}", flush=True)
    except Exception as exc:
        print(f"FAIL: Window capture: {exc}", flush=True)
        window.destroy()
        return False

    window.destroy()
    return False

window.show_all()

print("GTK theme:", Gtk.Settings.get_default().get_property(
    "gtk-theme-name"), flush=True)

GLib.timeout_add(500, verify)
GLib.timeout_add(1500, capture)

Gtk.main()
