"""One Pack, One Seriously Upgraded Bowl — entry program.

Writes one complete upgraded instant-noodle recipe for a single pack
to /output/entry.txt and self-checks the house gate before exiting:
UTF-8 text, 1 to 1000 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "Brown-Butter Miso Ramen, one pack, one bowl.\n"
    "Broth: 1 pack chicken ramen + seasoning, 1 tbsp white miso, 1 tbsp butter, "
    "1 tsp sesame oil, 1 tsp lime juice, 1/2 tsp chilli flakes.\n"
    "Protein: 80 g sliced chicken thigh.\n"
    "Vegetables: 60 g sliced mushrooms, 1 spring onion, a handful of spinach.\n"
    "Egg: 1 egg, soft-boiled 6.5 min.\n"
    "Toppings: 1 tsp sesame seeds, 1 tsp chilli crisp.\n"
    "Cook: boil 500 ml water, medium-high. Egg in 6.5 min, cool and peel. "
    "Same water: chicken 2 min, mushrooms 1 min, noodles + seasoning 2.5 min. "
    "Off heat, whisk in miso and butter till glossy, stir in spinach to wilt, lime last.\n"
    "Serve: noodles in bowl, ladle broth over, top with halved egg, spring onion, "
    "sesame, chilli crisp.\n"
    "Variations: (1) use 100 g firm tofu + 1 tbsp peanut butter instead of chicken; "
    "(2) lemon instead of lime, add 2 tbsp sweetcorn.\n"
    "Tips: (1) pull noodles 30 sec early — they keep cooking in the bowl; "
    "(2) miso and butter go in off heat or they turn grainy; "
    "(3) lime last keeps the broth bright, not flat."
)


def self_check(text: str) -> None:
    """House gate: 1-1000 chars, UTF-8, not only white space."""
    if not isinstance(text, str):
        raise SystemExit("self-check failed: entry is not text")
    text.encode("utf-8")  # raises on non-UTF-8-encodable content
    if not 1 <= len(text) <= 1000:
        raise SystemExit(
            f"self-check failed: entry is {len(text)} chars, gate needs 1-1000"
        )
    if not text.strip():
        raise SystemExit("self-check failed: entry is only white space")
    if text != text.strip("\n"):
        raise SystemExit("self-check failed: entry has leading/trailing blank lines")
    # Every judge criterion needs its own section present in the text.
    for section in ("Broth:", "Protein:", "Vegetables:", "Egg:", "Toppings:",
                    "Cook:", "Serve:", "Variations:", "Tips:"):
        if section not in text:
            raise SystemExit(f"self-check failed: missing section {section}")


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
