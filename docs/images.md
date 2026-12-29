# Print images in the terminal

Run this in a jterm shell with the executable on PATH. From the workspace
root, try `./jterm/out/jterm --imgcat ./gui/examples/hello.png`.

```sh
jterm --imgcat hello.png
```

![The shell prompt returns below the image printed by jterm --imgcat](@/images.png)

`--imgcat` validates one local file, then sends the bytes to standard
output. It needs no display and works over SSH. PNG, JPEG, GIF, BMP,
QOI and static lossless WebP use the [image decoders](https://jihoop-lang.github.io/image/formats/).
The preview fits the available space. Scroll back to see it again.
Erasing or writing over its cells removes the placement.

`--imgcat` transmits the original bytes. When displaying an OSC 1337 file,
jterm reads the EXIF orientation in JPEG, PNG or lossless WebP before
calculating its size. Kitty PNG crops keep the sender's stored pixel
coordinates.

## Transfer protocols

* [iTerm2 inline files](https://iterm2.com/documentation-images.html)
  use OSC 1337 with `File=inline=1`. Width and height accept cells,
  pixels (`px`), percentages or `auto`. Use `preserveAspectRatio=0` to stretch.
* The [Kitty graphics protocol](https://sw.kovidgoyal.net/kitty/graphics-protocol/)
  supports direct transfers (`t=d`) of RGB, RGBA or PNG, including chunks
  and zlib compression. Query, transmit, display, crop or delete using
  image and placement IDs. Use `c` and `r` for cell dimensions and `C=1`
  to leave the cursor in place. File paths, shared memory and downloads
  are disabled.

## Memory limits

Each transfer accepts up to 16 MiB after Base64 decoding and up to
8,388,608 pixels, with a maximum of 8,192 per axis. Each session keeps
up to 32 images and 64 placements within a 64 MiB budget for pixel data
and playback buffers. Oldest entries leave first. GIFs advance only
while visible. The PTY reports grid pixels and answers CSI `14t` and `16t`.
