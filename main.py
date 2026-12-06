"""Emit the competition entry for one perfect Indonesian dish.

This program produces a single text file, ``entry.txt``, containing the
finished recipe for Ayam Taliwang, Lombok's fire-grilled chicken. The
recipe text is held as a fixed constant below and is written out exactly
as given, so repeated runs always yield identical bytes.

Nothing here reaches the network, reads credentials, or depends on the
clock; the only outside input is the ``OUTPUT_DIR`` environment variable,
which selects where ``entry.txt`` is placed (``/output`` when unset).
"""

import os
from pathlib import Path


# The complete entry, word for word. Kept as one literal so that what is
# written to disk matches the approved text character for character.
RECIPE = """AYAM TALIWANG — Lombok's fire-grilled chicken (serves 4)
Charred and lacquered in chilli, smoky-sweet, falling off the bone; lime and kangkung tame the heat.

Chicken: 1 whole chicken (1.2 kg), butterflied; 8 red chillies, 4 bird's-eye chillies, 6 shallots, 4 garlic cloves, 1 tsp shrimp paste, 2 tbsp palm sugar, 1 tbsp tamarind water, 1 tsp salt, 2 tbsp oil, 200 ml water.
Plecing: 200 g kangkung, 2 tomatoes, 3 bird's-eye chillies, 1 tsp shrimp paste, 1 lime.

1. Pound chillies, shallots, garlic and shrimp paste; stir in sugar, tamarind, salt and oil. Rub over the chicken, under the skin; rest 30 minutes.
2. Simmer in the paste with the water, covered, 20 minutes, turning once, until nearly dry and tender.
3. Grill over medium-hot coals 4 minutes a side, basting with pan juices, until blistered and charred; juices run clear (75 C).
4. Blanch kangkung 1 minute; pound tomato, chillies, lime and shrimp paste to a raw sambal; toss.
Serve torn over warm rice, the plecing beside it."""


def output_directory() -> Path:
    """Return the directory for the entry file from the environment."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def write_entry(target_dir: Path) -> Path:
    """Create ``target_dir`` if needed and write the recipe into it."""
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8", newline="")
    return entry_path


def main() -> None:
    path = write_entry(output_directory())
    print(f"Wrote {path} ({len(RECIPE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
