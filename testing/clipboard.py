"""An independent owner and requester on the private X server."""
import subprocess
import tkinter

window = tkinter.Tk()
window.withdraw()
assert window.clipboard_get() == "한글"
window.clipboard_clear()
window.clipboard_append("echo from clipboard 한글 >pasted")
window.update()
subprocess.run(["xdotool", "key", "ctrl+shift+v"], check=True)
window.after(450, window.quit)
window.mainloop()
subprocess.run(["xdotool", "key", "Return"], check=True)
window.destroy()
