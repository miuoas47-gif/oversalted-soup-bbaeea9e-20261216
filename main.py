#!/usr/bin/env python3
"""Write a short rescue plan for an oversalted pot of vegetable soup."""

import os

ENTRY = """1. Off heat, ladle 1 litre broth from the 3-litre pot into a jug; freeze later as salty stock. (2 minutes)
2. Add 600 ml hot water and 250 g potato and carrot in 1 cm dice. (3 minutes)
3. Simmer gently 9 minutes, add 150 g frozen peas, then simmer 3 more minutes until potato is tender; never reduce.
4. Stir in 1 tablespoon lemon juice, 1 teaspoon sugar, 2 tablespoons olive oil, chopped parsley. Taste; add reserved broth by spoonfuls only if flat. (2 minutes)
5. Serve over unsalted rice or plain bread.
Why: replacing a third of salty broth with water and unsalted bulk dilutes salt; acid, sweetness and fat soften its bite.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    assert "http" not in ENTRY.lower()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words -> {path}")


if __name__ == "__main__":
    main()
