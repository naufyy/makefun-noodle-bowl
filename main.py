"""Entry program: writes the final text to /output/entry.txt.

One complete one-pack noodle upgrade recipe (844 chars,
gate allows 1-1000)."""
import os

TEXT = "Upgrade one pack of miso ramen. Broth boost: stir 2 tbsp tinned chopped tomatoes and 20g grated parmesan into the soup with 1 tsp white miso. Protein: 60g diced bacon, fried 3 min until crisp. Vegetables: 80g baby spinach and 4 sliced spring onions. Egg: 1 soft egg, boiled 6 min 30 sec, halved. Toppings: 1 tbsp fried garlic and a pinch of black pepper. Cook: fry bacon 3 min, set aside; boil 500ml water, cook noodles 3 min, stir in the soup sachet, tomatoes, miso and parmesan; add spinach for the last 30 sec; top with bacon, spring onions, egg, garlic and pepper. Variations: swap bacon for 80g sliced mushrooms fried in butter; swap parmesan for 1 tbsp peanut butter. Tips: add the cheese off the heat so it melts without clumping; wilt spinach in the soup, not in the water; eat within 5 min before the noodles swell and drink the broth."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
