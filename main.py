"""Defend Your Weirdest Food Combo in One Line — entry for make.fun.

The combo defended here is the classic Indonesian pairing of avocado
blended with chocolate condensed milk (es alpukat susu cokelat). To an
outsider it reads as a mistake — avocado belongs in guacamole, chocolate
belongs in dessert — but the pairing follows its own texture and
temperature logic. Avocado is essentially butter that grew on a tree:
rich, mild, and creamy enough to carry fat-soluble chocolate flavour
without any cooking. Served icy cold, the blend firms up in the mouth
exactly like a mousse, and the condensed milk supplies both the sugar
and the dairy body that a mousse would normally get from an oven-set
custard or whipped cream. One sentence makes that whole case: concede
the guacamole joke up front, then win on texture (tree butter) and
temperature (an icy sip that behaves like chocolate mousse that never
met an oven).
"""

LINE = "Avocado blended with chocolate condensed milk sounds like guacamole that gave up, but avocado is butter that grew on a tree — one icy sip and it's chocolate mousse that never met an oven."


def render() -> str:
    """Return the entry line, asserting it fits the 1-199 character gate."""
    line = LINE
    assert 1 <= len(line) <= 199, f"line must be 1-199 characters, got {len(line)}"
    # The competition gate is exactly one single line of 1-199 characters.
    assert "\n" not in line and line.strip(), "line must be a single non-blank line"
    return line


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render())


if __name__ == "__main__":
    main()
