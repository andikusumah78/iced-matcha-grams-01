import os

TEXT = """Iced Matcha Latte (1 glass)
4g ceremonial matcha
60g water at 75°C
10g honey or sugar syrup
150g cold milk
120g ice

1. Sift matcha into a bowl, add the 75°C water.
2. Whisk in a fast W motion for 20 seconds until frothy, no lumps.
3. Stir in the sweetener until dissolved.
4. Fill a glass with ice, then pour in the cold milk.
5. Pour matcha slowly over a spoon so it layers on top. Stir, then drink.

Tip: whisk at 1:15 matcha to water; water hotter than 80°C turns matcha bitter.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
