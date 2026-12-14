"""The Funniest Excuse You Overslept With entry. Gate: 1-120 chars.

Candidates:
1. "My bed filed a restraining order against my alarm clock, and
   legally I had to stay." -- legal framing makes surrender sound
   mandatory; "legally" is the timing word.
2. "I didn't oversleep; a dream meeting ran long." -- clean, familiar.
3. "Five alarms rang; my dreams put them on silent." -- decent image,
   weaker punch than the restraining order.
Winner: 1. Nobody else will bring paperwork to bed.
"""

LINE = (
    "My bed filed a restraining order against my alarm clock, "
    "and legally I had to stay."
)
MAX_CHARS = 120


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
