import os

LINE = """Black Opium-inspired kitchen perfume, 30.00 g batch (about 30 ml); weigh on a 0.01 g scale.
Top pear/pink pepper, heart coffee/jasmine/orange blossom, base vanilla/patchouli/cedar. Weigh: perfumer's alcohol 96% 25.30 g; vanillin 1.20 g; jasmine absolute 10% in DPG 0.90 g; orange blossom absolute 10% in DPG 0.60 g; coffee CO2 0.60 g; patchouli oil 0.60 g; Virginia cedarwood oil 0.60 g; pink pepper CO2 0.15 g; isoamyl acetate (pear) 0.05 g. Total 30.00 g.
Dissolve vanillin in the alcohol in a warm water bath (no flame), cool, add patchouli, cedar, coffee, jasmine, orange blossom, pink pepper, pear last. Shake, seal in dark glass, label date, macerate 14 days shaking daily, cure 7 more days untouched, chill 2 h, paper-filter into a spray bottle. Too sweet: next batch vanillin 1.00 g, alcohol +0.20 g.
Patch-test inner elbow, wait 24 h; avoid eyes/broken skin, stop if irritated. Flammable: keep from flame/children. Inspired-by only; check each supplier's IFRA limit before wearing."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
