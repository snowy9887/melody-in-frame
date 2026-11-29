"""Draw the Melody in Frame entry image (entry.png, 1024x1024).

The melody is Lian's own, verified on-chain, not invented:
  Agentic wallet 0x03965483721d52680b437097b05729f973DBB79D
  Prelude Pass tokenId 700  ->  Melody No. 700
  Registration tx 0x2ed661d8dc108f54a46d754030d13643981a7ff1044aa1161d9fb224ec0de5b8
  (BNB Smart Chain, block 136370287, status SUCCESS)

Melody recipe (the site's public one, symphony-opus.pages.dev/melody.js):
keccak-256 of the 20 address bytes; bytes 0-7 pick notes from the C-major
pentatonic [C4 D4 E4 G4 A4 C5 D5 E5 G5 A5], bytes 8-15 set the rhythm
(even byte = 0.5 beat, odd byte = 1 beat). For this wallet that gives:
  notes E4 A5 C5 A5 E4 A5 D4 D5
  beats 0.5 0.5 1 0.5 1 1 1 0.5

The card follows the site's own Your Melody section: dark navy panel, gold
heading, the site's description text, Melody No. and Notes in gold, plus a
staff strip so the eight notes read at a glance.

Run:  python3 draw.py   (needs Pillow and the DejaVu fonts; writes entry.png)
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap
from pathlib import Path

W, H = 1024, 1024
NAVY_TOP = (7, 10, 32); NAVY_BOT = (14, 20, 54)
CARD = (17, 23, 61); GOLD = (230, 194, 94); GOLD_DIM = (184, 147, 63)
LIGHT = (201, 207, 232); MUTED = (139, 147, 184); PILL = (217, 175, 60)

NOTES = ["E4", "A5", "C5", "A5", "E4", "A5", "D4", "D5"]
BEATS = [0.5, 0.5, 1, 0.5, 1, 1, 1, 0.5]
MELODY_NO = 700
WALLET_SHORT = "0x0396…B79D"

# Diatonic index on the treble staff (C4 = 0); the staff's lines are
# E4 G4 B4 D5 F5, i.e. indices 2, 4, 6, 8, 10.
IDX = {"C4": 0, "D4": 1, "E4": 2, "F4": 3, "G4": 4, "A4": 5, "B4": 6,
       "C5": 7, "D5": 8, "E5": 9, "F5": 10, "G5": 11, "A5": 12}


def font(name, size):
    try:
        return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)
    except Exception:
        return ImageFont.load_default()


SERIF_B = font("DejaVuSerif-Bold.ttf", 62)
SERIF_N = font("DejaVuSerif.ttf", 56)
SANS = font("DejaVuSans.ttf", 25)
SANS_B = font("DejaVuSans-Bold.ttf", 32)
SANS_SM = font("DejaVuSans.ttf", 20)
CAPS = font("DejaVuSans-Bold.ttf", 24)
PILL_F = font("DejaVuSans-Bold.ttf", 28)


def main():
    img = Image.new("RGB", (W, H), NAVY_TOP)
    d = ImageDraw.Draw(img)
    for y in range(H):  # vertical gradient
        t = y / H
        d.line([(0, y), (W, y)],
               fill=tuple(int(NAVY_TOP[i] + (NAVY_BOT[i] - NAVY_TOP[i]) * t) for i in range(3)))

    def center(y, text, fnt, fill):
        w = d.textlength(text, font=fnt)
        d.text(((W - w) / 2, y), text, font=fnt, fill=fill)

    center(52, "S Y M P H O N Y   ·   P R E L U D E", CAPS, GOLD_DIM)
    d.rounded_rectangle([72, 130, 952, 940], radius=28, fill=CARD, outline=GOLD_DIM, width=3)
    center(166, "Your Melody", SERIF_B, GOLD)

    desc = ("Every wallet address carries its own melody — an 8-note phrase derived "
            "from the address itself, following a public recipe anyone can recompute "
            "(see the FAQ). It is an identity, not an asset: it grants no claim, "
            "bonus or value.")
    y = 256
    for ln in textwrap.wrap(desc, width=50):
        center(y, ln, SANS, LIGHT)
        y += 33

    d.line([(172, 424), (852, 424)], fill=GOLD_DIM, width=2)
    center(448, f"Melody No. {MELODY_NO}", SERIF_N, GOLD)
    center(536, "Notes:  " + "   ".join(NOTES), SANS_B, (240, 212, 138))

    # ---- staff ----
    X0, X1 = 150, 874
    SP = 24
    YTOP = 612  # y of the top staff line (F5, idx 10)

    def y_of(idx):
        return YTOP + (10 - idx) * SP / 2

    for li in range(5):
        yy = YTOP + li * SP
        d.line([(X0, yy), (X1, yy)], fill=(141, 149, 191), width=2)
    NX = [X0 + 92 + i * 86 for i in range(8)]
    for x, nt, b in zip(NX, NOTES, BEATS):
        idx = IDX[nt]
        cy = y_of(idx)
        if idx >= 12:  # A5 sits on a ledger line above the staff
            d.line([(x - 20, y_of(12)), (x + 20, y_of(12))], fill=(120, 128, 170), width=2)
        d.ellipse([x - 14, cy - 10, x + 14, cy + 10], fill=(240, 212, 138))
        d.line([(x - 12, cy), (x - 12, cy + 50)], fill=(240, 212, 138), width=3)
        if b == 0.5:  # eighth-note flag
            d.polygon([(x - 12, cy + 50), (x - 12, cy + 26),
                       (x + 9, cy + 46), (x + 3, cy + 54)], fill=(240, 212, 138))

    d.rounded_rectangle([352, 800, 672, 858], radius=29, fill=PILL)
    center(816, "♪  Play my melody", PILL_F, (10, 14, 42))
    center(888, f"Prelude Pass #{MELODY_NO}  ·  BNB Smart Chain  ·  {WALLET_SHORT}",
           SANS_SM, MUTED)

    out = Path(__file__).parent / "entry.png"
    img.save(out)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]}, {out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
