import os

OUTPUT_PATH = "/output/entry.txt"

TEXT = """Midnight Espresso, No Sugar — 20 g batch, inspired-by only
Weigh (g): perfumer's alcohol 16.00; black coffee CO2 extract 1.40; vanilla absolute 0.90; patchouli oil 0.40; jasmine absolute 0.35; pear accord 0.30; orange blossom absolute 0.25; cedarwood oil 0.25; pink pepper oil 0.15. Total 20.00 g (20% concentrate).
Coffee leads vanilla 14:9, so it stays dark and bitter, not cafe-sweet; florals and pear only lift, patchouli and cedar ground it.
Mix: in amber glass, add patchouli, cedar, vanilla, then coffee; swirl. Add jasmine, orange blossom, pear, pink pepper; swirl. Pour in the alcohol slowly, cap, shake 1 minute.
Macerate dark and cool 4 weeks: shake daily in week 1, then weekly. Chill 24 hours, coffee-filter into a spray bottle, cure 2 more weeks; check on a blotter weekly.
Safety: check each material's supplier IFRA limit first. Patch-test 1 spray on the inner elbow, wait 24–48 hours; stop if red or itchy. Avoid eyes, broken skin and flames; do not ingest.
"""


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
