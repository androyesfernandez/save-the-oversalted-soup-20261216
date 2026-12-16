"""Save the Oversalted Soup.

Writes one practical rescue plan (numbered steps plus a why line)
to entry.txt inside OUTPUT_DIR, defaulting to /output.
"""

import os

TEXT = """1. Kettle on. Ladle half the soup into a jug; keep it.
2. Refill with hot water to the original level. Stir in 2 cups frozen vegetables and 1 potato, diced 1cm.
3. Simmer, lid on, 10 minutes. Taste a spoonful: still harsh, swap 1 cup soup for hot water, simmer 2 minutes; bland, stir reserve back a ladle at a time.
4. Off heat, add 1 tablespoon olive oil, 1 teaspoon lemon juice, pepper and a pinch of sugar. Rest 2 minutes; serve with plain bread.
5. Freeze reserve as a salty base for an unsalted pot.
Why: swapping salty liquid for water and unsalted vegetables dilutes every spoonful; oil, acid and sugar balance the finish."""


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
