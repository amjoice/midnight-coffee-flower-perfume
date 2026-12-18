import os

ENTRY = """Midnight Coffee Flower (inspired by Black Opium) — 50g, 15% eau de parfum (~55ml).

Weigh on a 0.1g scale into clean glass:
Sparkling top: pear accord 0.7g, pink pepper oil 0.3g, orange blossom absolute 0.8g.
Dark heart: coffee CO2 extract 1.6g, jasmine absolute 1.1g.
Warm base: vanillin crystals 1.4g, patchouli oil 0.8g, cedarwood oil 0.8g.
Perfumer's alcohol (190-proof ethanol) 42.5g. Concentrate 7.5g; total 50.0g.

Dissolve vanillin in half the alcohol (lukewarm bath if crystals linger). Stir in patchouli and cedarwood, then coffee and jasmine, lastly the top notes so pear stays bright. Add remaining alcohol, cap, shake 1 minute. Macerate 3–4 weeks cool/dark: shake daily week 1, then weekly. Chill overnight, coffee-filter into a spray bottle; cure 1 week.

Safety: obey suppliers' IFRA/allergen limits. Patch-test 1 spray inside the elbow; wait 24–48 hours, stop if red, itchy or burning. Avoid eyes/broken skin. Flammable: keep from flame/heat, never ingest, away from children."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
