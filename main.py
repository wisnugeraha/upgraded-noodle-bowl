"""One Pack, One Seriously Upgraded Bowl.

Writes the competition entry — one upgraded instant-noodle recipe for a single
pack, kept under the 1000-character gate — to /output/entry.txt and prints it.
"""

ENTRY = """GOLDEN MISO NOODLES — ONE PACK, UPGRADED
Broth: 1 pack noodles + seasoning, 400 ml water, 1 tbsp miso, 1 tsp soy, 1 tsp chilli crisp, 1/2 tsp sesame oil.
Protein: 60 g chicken thigh, sliced (or 80 g firm tofu).
Veg: 1 spring onion, sliced; 40 g spinach; 50 g mushrooms, sliced.
Egg: 1 large egg. Toppings: 1 tsp sesame seeds, 1/2 sheet nori.
1. Boil 400 ml water on high; add chicken, simmer 2 min medium.
2. Add noodles, seasoning, miso, soy; cook 2 min.
3. Add mushrooms and spinach; cook 1 min.
4. Crack in the egg, cover, low heat 2 min for a jammy yolk.
5. Off heat, stir in sesame oil and chilli crisp. Rest 30 sec; top with onion, sesame, nori.
Variations: (1) Spicy peanut — swap miso for 1 tbsp peanut butter. (2) Breakfast — swap chicken for 2 rashers bacon; fry the egg.
Tips: (1) Cook noodles 30 sec short of packet time; they finish in the broth. (2) Keep miso off a rolling boil so it stays fragrant. (3) Eat at once — noodles drink the broth fast."""

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[chars: {len(ENTRY)} / 1000]")
