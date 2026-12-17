"""The case for exactly one more dependency, in a single line."""

import os

# The joke is built from the dependency tree it claims to simplify.
CHAIN = ["is-odd", "is-even", "is-number", "kind-of", "left-pad-forever"]


def plea() -> str:
    tree = " -> ".join(CHAIN)
    line = (
        f"I only need one more dependency; {tree} is not a tree, "
        "it is a family reunion I refuse to host."
    )
    return line


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(plea() + "\n")
