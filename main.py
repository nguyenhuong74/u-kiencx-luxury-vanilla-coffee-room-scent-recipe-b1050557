"""Write a luxury vanilla-coffee room scent recipe to /output/entry.txt."""
import os
import sys

ENTRY = 'Velvet Vanilla-Coffee Simmer Pot\n\nIngredients: 750 ml water; 3 tbsp coffee beans, lightly cracked; 2 tsp vanilla extract; 1 vanilla pod, split (or 1 tsp extra extract); 2 strips orange peel, 5 cm each, no pith; 1 tsp cocoa powder; 2 green cardamom pods, crushed; 1 tsp brown sugar; pinch of salt.\n\n1. Put everything except vanilla in a small pan. Bring to a bare simmer on low heat; never boil.\n2. Stir in vanilla, half-cover, simmer 20 minutes. Top up with 100 ml hot water if needed.\n3. Rest off heat 5 minutes, then set pan on a heatproof mat in the room. Reheat gently 5 minutes to refresh; discard after 24 hours.\n\nScent: warm espresso softened by creamy vanilla, lifted by orange, cocoa and spice—like a quiet luxury café. Room scent only; never apply to skin or drink.\n'


def main() -> None:
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    if not (1 <= len(text) <= 800) or not text.strip():
        raise ValueError(f"entry length {len(text)} outside 1-800 gate")
    # Validate UTF-8 encodability before writing.
    text.encode("utf-8")
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return
        except OSError:
            continue
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
