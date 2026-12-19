import os

ENTRY = """Libre-Inspired Kitchen Perfume (10g)
Original lavender-forward inspired-by blend, not Libre's proprietary formula. Use a 0.01g scale.
Top: mandarin 0.25g, blackcurrant 0.10g, petitgrain 0.15g.
Heart: lavender 0.45g, orange blossom 0.30g, jasmine 0.20g.
Base: musk 0.15g, vanilla 0.25g, cedar 0.10g, ambergris accord 0.05g.
Perfumer's alcohol 8.00g.
Mix: Tare a clean 10ml spray bottle on the scale. Add base, then heart, then top oils one by one; add alcohol last. Cap, shake 30 seconds, label with the date. Macerate in a dark cupboard 14 days, shaking daily, then rest 2 days before wearing.
Safety: Patch-test one spray on your inner elbow and wait 24 hours; do not use if it itches or reddens."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
