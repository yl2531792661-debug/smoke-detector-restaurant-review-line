"""Smoke Detector Restaurant Review.

Angles drafted:
1. Five stars for ambition: the toast achieved charcoal, the eggs achieved smoke signals, and I, the critic on the ceiling, was forced to scream through the entire tasting menu.
2. Ambitious plating: carbonised toast, chicken in its final form, and a jus of pure smoke — I applauded the way I can, at ninety decibels, until someone opened a window.
3. The chef called it 'blackened'; I called the fire brigade in spirit — charcoal toast, cremated chicken, and a smoke so thick I could only review it by screaming.

Winner: Angle 2. 'Chicken in its final form' and a jus of pure smoke are the tasting-menu details, and applauding at ninety decibels is the detector's only possible review.
"""

import os
from pathlib import Path

ENTRY = 'Ambitious plating: carbonised toast, chicken in its final form, and a jus of pure smoke — I applauded the way I can, at ninety decibels, until someone opened a window.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, "entry must be 1 to 180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "ninety decibels" in ENTRY and "carbonised toast" in ENTRY, "review must keep the applause and the toast"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: the detector applauds at ninety decibels because screaming
# is the only review a ceiling critic can file.
