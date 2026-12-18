import os

ENTRY = """Midnight Coffee Flower (inspired by Black Opium) — 50g, 15% eau de parfum (about 55ml)

Weigh on a 0.1g scale into a glass bottle.
Top: pear accord 0.7g, pink pepper essential oil 0.3g, orange blossom absolute 0.8g.
Heart: coffee CO2 extract 1.6g, jasmine absolute 1.1g.
Base: vanillin crystals 1.4g, patchouli essential oil 0.8g, cedarwood essential oil 0.8g.
Perfumer's alcohol (190-proof ethanol) 42.5g. Total 50.0g.

Stir vanillin into half the alcohol until dissolved. Add base, then heart, then top ingredients. Add remaining alcohol, cap, shake 1 minute. Macerate 3–4 weeks in a cool, dark cupboard: shake daily in week 1, then weekly. Filter through a coffee filter into a spray bottle; cure 1 more week.

Safety: check each supplier's IFRA/allergen limits. Patch-test 1 spray inside the elbow; wait 24–48 hours—do not use if red, itchy or burning. Avoid eyes/broken skin. Flammable: keep from flame/heat, never ingest, store away from children."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
