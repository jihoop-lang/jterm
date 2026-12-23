"""Record the terminal bytes for a mouse-aware application."""
import os
from pathlib import Path
import tty

tty.setraw(0)
os.write(1, b"\x1b[?1002h\x1b[?1006h")
Path("ready").write_text("ready\n")
data = bytearray()
while not data.endswith(b"!"):
    block = os.read(0, 1024)
    if not block:
        raise EOFError("mouse stream closed")
    data.extend(block)
Path("events").write_bytes(data.replace(b"\x1b", b"ESC"))
