"""Send the input-method fixture to our own virtual KWin only."""
import os
from pathlib import Path
import socket
import struct
import sys
import time


def word(n):
    return struct.pack("=I", n)


def string(s):
    data = s.encode() + b"\0"
    return word(len(data)) + data + bytes(-len(data) % 4)


def request(obj, opcode, data):
    conn.sendall(word(obj) + word((8 + len(data)) << 16 | opcode) + data)


def key(code, pressed):
    request(3, 10, word(code) + word(pressed))  # keyboard_key, evdev codes
    time.sleep(0.015)


def type_keys(*codes):
    for code in codes:
        key(code, 1)
        key(code, 0)


def toggle():
    # The Fcitx profile uses Ctrl+J. ibus-hangul uses Shift+Space.
    modifier, trigger = (29, 36) if sys.argv[3] == "fcitx" else (42, 57)
    key(modifier, 1)
    type_keys(trigger)
    key(modifier, 0)
    time.sleep(0.15)


# Never resolve a default Wayland display. Check both the server pid and
# its launch mode before requesting KDE's test-only input interface.
pid = int(sys.argv[1])
conn = socket.socket(socket.AF_UNIX)
conn.connect(os.path.join(os.environ["JBUILD_TMP"], "run", "jterm"))
peer = struct.unpack("=iii", conn.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))[0]
if peer != pid or b"--virtual" not in Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0"):
    raise SystemExit("The display must belong to the virtual KWin fixture")
request(1, 1, word(2))  # get_registry
request(2, 0, word(int(sys.argv[2])) + string("org_kde_kwin_fake_input") + word(4) + word(3))
request(3, 0, string("jterm tests") + string("Test composition on a private virtual display"))
time.sleep(0.2)
toggle()
type_keys(34, 37, 31, 19, 50, 30, 14, 33)  # 한금, Backspace, ㄹ
time.sleep(0.2)
Path("partial").write_bytes(Path("result").read_bytes())
type_keys(28)
toggle()
type_keys(34, 37, 31, 19, 50, 33, 28)  # gksrmf, Return
conn.close()
