"""One Perfect Dish: Nasi Goreng Kambing Kebon Sirih.

Writes a single concrete Indonesian recipe (dish, ingredients with
amounts, clear steps) to the grader's output file.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Nasi Goreng Kambing Kebon Sirih (serves 2): wok-fry 300g diced goat "
    "meat in 2 tbsp oil until charred at the edges; push aside, scramble "
    "2 eggs, then add 400g cold jasmine rice, 3 tbsp kecap manis, 2 tsp "
    "sambal, 1 tsp ground cumin and a pinch of white pepper, tossing over "
    "fierce heat until every grain glistens and smells of smoke; fold in "
    "sliced shallot, spring onion and a squeeze of lime, serve with acar "
    "timun and a fried egg on top — salty, sweet, smoky, and unmistakably "
    "Jakarta at midnight."
)


def resolve_output_path():
    """Pick where the entry text goes, in grader order.

    1. $ENTRY_OUT (a file path, or a directory holding entry.txt)
    2. $MAKEFUN_OUTPUT_DIR (same treatment)
    3. /output/entry.txt (the sandbox default)
    4. ./entry.txt in the current working directory (last resort)
    """
    for raw in (os.environ.get("ENTRY_OUT"), os.environ.get("MAKEFUN_OUTPUT_DIR")):
        if raw:
            candidate = Path(raw)
            if candidate.is_dir():
                return candidate / "entry.txt"
            if candidate.is_file() or candidate.suffix == ".txt":
                return candidate
            return candidate / "entry.txt"
    output_dir = Path("/output")
    if output_dir.is_dir() and os.access(output_dir, os.W_OK):
        return output_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main():
    destination = resolve_output_path()
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        destination = Path.cwd() / "entry.txt"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"wrote {len(ENTRY_TEXT)} chars to {destination}")


if __name__ == "__main__":
    main()
