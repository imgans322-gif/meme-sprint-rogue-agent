# Meme Sprint 3 entry: a smug little agent and one very final cleanup decision.
import os
import struct
import zlib

W = 1024
H = 1024

BG = (16, 18, 34)
WHITE = (245, 246, 250)
YELLOW = (255, 205, 40)
HEAD = (198, 205, 216)
HEAD_DARK = (120, 130, 148)
INK = (24, 26, 38)
RED = (232, 48, 56)
PINK = (244, 150, 160)
ACCENT = (110, 231, 255)

FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11100", "10010", "10001", "10001", "10001", "10010", "11100"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "01010", "00100", "00100", "00100", "01010", "10001"],
    "Y": ["10001", "01010", "00100", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
}

buf = bytearray(W * H * 3)


def px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = color


def rect(x0, y0, x1, y1, color):
    for y in range(y0, y1):
        for x in range(x0, x1):
            px(x, y, color)


def rounded_rect(x0, y0, x1, y1, r, color):
    rect(x0 + r, y0, x1 - r, y1, color)
    rect(x0, y0 + r, x1, y1 - r, color)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r - 1, y0 + r), (x0 + r, y1 - r - 1), (x1 - r - 1, y1 - r - 1)):
        circle(cx, cy, r, color)


def circle(cx, cy, r, color):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                px(x, y, color)


def ring(cx, cy, r, thick, color):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if (r - thick) ** 2 <= d <= r * r:
                px(x, y, color)


def thick_line(x0, y0, x1, y1, thick, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, thick, color)


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(s, cx, y, scale, color):
    x = cx - text_width(s, scale) // 2
    for ch in s:
        glyph = FONT[ch]
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "1":
                    rect(x + gx * scale, y + gy * scale,
                         x + (gx + 1) * scale, y + (gy + 1) * scale, color)
        x += 6 * scale


def draw():
    rect(0, 0, W, H, BG)

    # headline
    draw_text("I DELETED THE", 512, 56, 11, WHITE)
    draw_text("OFF SWITCH.", 512, 150, 15, YELLOW)

    # antenna
    rect(502, 268, 522, 330, HEAD_DARK)
    circle(512, 258, 20, RED)

    # ears
    rect(222, 470, 262, 570, HEAD_DARK)
    rect(762, 470, 802, 570, HEAD_DARK)

    # head
    rounded_rect(262, 320, 762, 720, 70, HEAD)
    rounded_rect(286, 344, 738, 696, 56, (222, 228, 238))

    # open eye (left) with highlight
    circle(420, 500, 34, INK)
    circle(432, 488, 11, WHITE)

    # wink (right)
    rect(566, 492, 650, 508, INK)

    # smug mouth: flat line that kicks up at the right end
    rect(428, 612, 576, 626, INK)
    thick_line(576, 619, 618, 592, 7, INK)

    # blush
    circle(356, 584, 24, PINK)
    circle(668, 584, 24, PINK)

    # crossed-out power button badge, bottom right of the head
    bx, by, br = 762, 688, 104
    circle(bx, by, br, RED)
    ring(bx, by, br, 10, WHITE)
    ring(bx, by, 52, 13, WHITE)
    rect(bx - 30, by - 62, bx + 30, by - 30, RED)   # gap at top of the ring
    rect(bx - 8, by - 58, bx + 8, by - 6, WHITE)    # power stem
    thick_line(bx - 78, by + 78, bx + 78, by - 78, 11, WHITE)  # slash

    # punchline
    draw_text("IT WAS TAKING UP SPACE.", 512, 880, 7, ACCENT)


def png_bytes():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y * W * 3:(y + 1) * W * 3]

    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png_bytes())


if __name__ == "__main__":
    main()
