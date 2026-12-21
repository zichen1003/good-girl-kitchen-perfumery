#!/usr/bin/env python3
"""Write a DIY inspired-by kitchen perfumery recipe (stdlib only)."""
import os
import tempfile

TEXT = """Good Girl, Inspired: Kitchen Perfumery Recipe
DIY inspired-by, not affiliated/equivalent. ~30 ml, 20% concentrate. Need 0.01 g scale, beaker, amber spray bottle, gloves.
Concentrate 5.00 g (fragrance oils/absolutes): almond 0.40 g (8%), coffee 0.60 g (12%), tuberose 1.00 g (20%), jasmine sambac 0.90 g (18%), tonka bean 0.80 g (16%), cacao 0.50 g (10%), vanilla 0.80 g (16%).
Base: perfumer's alcohol 19.00 g + dipropylene glycol 1.00 g; batch 25.00 g.
Mix: tare beaker; add vanilla, tonka, cacao, almond, coffee, jasmine, tuberose; stir 2 min. Stir in glycol, then alcohol slowly; stir 3 min till clear. Funnel to bottle; label date/ingredients.
Cure: seal, cool/dark; shake daily week 1, then weekly. Macerate 4 weeks min., 6 best: coffee softens, florals bloom, tonka/vanilla round base.
Safety: patch-test inner elbow, wait 24 h; stop if red/itchy. Flammable\u2014no flame/heat. Avoid eyes, broken skin, ingestion. Not for children; pregnant/breastfeeding/sensitive: seek medical advice."""


def write_atomic(path, text):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    try:
        write_atomic("/output/entry.txt", TEXT)
    except OSError:
        write_atomic("./entry.txt", TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
