"""Donut Duel entry: writes the recipe to /output/entry.txt."""

RECIPE = """Cardamom Brioche Donuts, Brown-Butter Honey Glaze (12)
Dough: 350g bread flour, 180ml milk (40°C), 7g instant yeast, 50g sugar, 6g salt, ½tsp cardamom, 1 egg (50g), 50g soft butter; oil to fry.
Glaze: 60g butter, 180g icing sugar, 45ml milk, 1tbsp honey, ½tsp vanilla, pinch flaky salt.
1. Mix flour, yeast, sugar, salt, cardamom with milk and egg; rest 10min.
2. Knead 5min; work in butter bit by bit, knead 5-7min till smooth, elastic, slightly tacky.
3. Cover; rise warm 60-75min till doubled.
4. Roll 1.5cm thick on flour; cut 8cm rings/3cm holes (re-roll scraps once). Proof covered on floured parchment 30-40min till puffy; dent springs back slowly.
5. Heat 5cm oil to 175°C; fry 3 at a time 60-75s/side, deep golden (hold 170-180°C); holes 30s/side. Drain 1min.
6. Brown glaze butter 3-4min till amber/nutty; cool 2min, whisk in sugar, milk, honey, vanilla to a thick ribbon (+milk by tsp if stiff).
7. Dip warm tops, drip, sprinkle salt; set 10min. Pillowy, fragrant; best within 2h.
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
