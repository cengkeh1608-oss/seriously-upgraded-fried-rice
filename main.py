import os
from pathlib import Path

ENTRY = """SMOKY MISO-BUTTER FRIED RICE (2)
Rice: 400g cold cooked. Sauce: miso 18g, soy 10ml, mirin 10ml, rice vinegar 5ml, sugar 4g, sesame oil 3ml. Protein: chicken thigh 160g (1cm), bacon 40g. Veg: corn 120g, peas 80g, scallion whites 40g. Egg: 2 (100g)+salt 2g. Aromatics: garlic 10g, ginger 8g, scallion greens 20g, sesame 4g. Butter 20g, oil 10ml.
1 Mix sauce+eggs. Wok high, faint smoke. Oil+bacon 90s; chicken flat 60s, toss 60s browned.
2 Butter 30s, nutty foam. Corn+scallion whites char 90s; garlic+ginger 15s.
3 Rice, one layer: press 20s, lift/toss; repeat 3x/2min, grains crackle. Egg at edge 15s, chop ribbons.
4 Peas in. Sauce at hot edge, toss 30s glossy, no puddle. Off heat: greens+sesame.
Variations: A kimchi pork: pork 160g, kimchi 80g, gochujang 8g, no vinegar. B mushroom tofu: mushroom 180g, tofu puffs 120g, mushroom soy 5ml.
Tips: 1 Spread+chill rice 30min: grains separate. 2 Smoking wok, press, no nonstop stirring: smoky edges. 3 28ml sauce liquid at edge: never soggy."""


def validate_entry(text):
    if not (1 <= len(text) <= 1000):
        raise ValueError("entry must be 1-1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    required = ("Sauce:", "Protein:", "Veg:", "Egg:", "Aromatics:", "Variations:", "Tips:")
    missing = [marker for marker in required if marker not in text]
    if missing:
        raise ValueError("entry missing required sections: " + ", ".join(missing))
    if text.count("Tips: 1") != 1 or " 2 Smoking" not in text or " 3 28ml" not in text:
        raise ValueError("entry must keep three numbered grain tips")


def main():
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
