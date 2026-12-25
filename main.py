"""One-line recipe for the perfect bowl of ramen.

The line is built like a cook would build the bowl: a clear
chicken stock steeped with kombu off the boil so it stays
clean, a measured soy-and-mirin tare instead of a vague
splash, fresh thin noodles timed in seconds, a six-minute
egg, and scallions finished with smoking chicken oil so the
last thing in the bowl is also the thing you hear and smell
first. Every clause carries a number a cook can follow
tonight, and the sizzle lands at the end as the memorable
trick rather than a slogan about perfection.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Steep 5cm kombu in 400ml chicken stock 10 min off-boil; "
    "add 2 tbsp soy + 1 tbsp mirin; boil 120g fresh thin "
    "noodles 90 sec; top with a 6-min egg and scallions; "
    "sizzle with 1 tbsp smoking chicken oil."
)


def main() -> None:
    # One sentence, at most 200 characters, no title or list.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Broth, tare, noodles, toppings, then the sizzle last:
    # the oil is the trick, so nothing follows it.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
