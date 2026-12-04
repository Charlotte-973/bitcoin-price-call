"""Bitcoin Price Call entry: write one forecast to /output/entry.txt.

Forecast for BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026.
The price is baked in at build time: the grader sandbox has no network,
so this program only writes a fixed, researched text. Deterministic:
every run writes the exact same bytes.

How the $53,500 call was derived (research, 4 Dec 2026, ~07:00 UTC):
BTC traded near $51,800 after a -12% flush driven by US quantum-encryption
warnings. The Dec 3 range ran $59,640 (high) down to $50,855 (low), a
$8,785 drop with $2.64B of liquidations. A capitulation bounce retracing
~30% of that drop gives $50,855 + 0.30 x $8,785 = $53,490, rounded to
$53,500. Invalidation: a fresh break of $50,855 opens $50,000.
"""

import os

FORECAST = (
    "BTC/USD $53,500 at 21:00 WIB, 5 Dec 2026. The quantum-scare flush "
    "cut BTC from $59,640 to $50,855 (-12%, $2.64B liquidations); "
    "capitulation plus short-covering retraces ~30% of that $8,785 drop. "
    "Wrong if $50,855 breaks again \u2014 then $50,000 is next."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    text = FORECAST
    assert 1 <= len(text) <= 280, "forecast must be 1-280 characters"
    assert text.strip(), "forecast must not be only whitespace"
    text.encode("utf-8")  # gate: valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
