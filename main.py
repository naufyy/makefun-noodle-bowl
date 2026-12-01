"""One Pack, One Seriously Upgraded Bowl: The Tomato-Parmesan Miso Bowl.

A one-pack miso ramen upgrade listing exact quantities, timings, and
variations. Writes the entry text to /output/entry.txt.
"""

from pathlib import Path

ENTRY = """Upgrade one pack of miso ramen. Broth boost: stir 2 tbsp tinned chopped tomatoes and 20g grated parmesan into the soup with 1 tsp white miso. Protein: 60g diced bacon, fried 3 min until crisp. Vegetables: 80g baby spinach and 4 sliced spring onions. Egg: 1 soft egg, boiled 6 min 30 sec, halved. Toppings: 1 tbsp fried garlic and a pinch of black pepper. Cook: fry bacon 3 min, set aside; boil 500ml water, cook noodles 3 min, stir in the soup sachet, tomatoes, miso and parmesan; add spinach for the last 30 sec; top with bacon, spring onions, egg, garlic and pepper. Variations: swap bacon for 80g sliced mushrooms fried in butter; swap parmesan for 1 tbsp peanut butter. Tips: add the cheese off the heat so it melts without clumping; wilt spinach in the soup, not in the water; eat within 5 min before the noodles swell and drink the broth."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
