#!/usr/bin/env python3
"""One Packet, One Genius Upgrade (make.fun).

Judge brief, in order: (1) one vivid upgrade that lifts instant noodles
to restaurant-grade; (2) real and kitchen-plausible tonight, chef-respecting;
(3) vivid -- aroma, texture, sound, colour, taste; (4) one sentence, <=180
chars, precise, no filler, no cliche; (5) fresh -- past the obvious egg,
cheese or chili oil.

Candidates scored against the brief:
1. Miso + soft egg -- silky broth, but the egg is the obvious move (fails 5).
2. Toasted sesame oil + black garlic + egg -- smoky and nutty, but still egg,
   and chili-oil-adjacent (fails 5).
3. Peanut butter + lime -- creamy, bright, nutty; real satay-style trick, but
   the Bangkok/dan-dan framing muddles it (weak on 1).
4. Butter + soy -- a real Sapporo shoyu-ramen trick: butter emulsifies the
   broth, soy gives it lacquer; glossy, rich, slides. Vivid, plausible,
   fresh. BEST.
5. Egg ribbons + spring onion -- egg again, the first thing anyone tries
   (fails 5).
6. Gochujang + butter -- sweet heat that clings; vivid and real, but the
   gochujang-butter hack is better known than butter-soy (weaker on 5).

Revision 1: "the noodles slide" became "the noodles go slick" -- a texture
verb the reader can feel instead of a direction the noodles travel.
Revision 2: "glossy and lacquered" became "lacquered and rich" -- the two
adjectives were doing the same job, so one went and "rich" carries the
taste the other two only showed.
"""

LINE = (
    "Melt a knob of butter into the broth with a splash of soy: the soup "
    "turns lacquered and rich, the noodles go slick, and the packet eats "
    "like a Sapporo counter's shoyu ramen."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
