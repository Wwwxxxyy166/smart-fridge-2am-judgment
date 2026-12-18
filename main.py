import os

# The fridge has seen everything, and now it has the family group chat.
# Four visits, zero changes inside, one very patient appliance reporting in.
ENTRY = """Family, logging his fourth 2 a.m. visit tonight: nothing inside has changed since visit three, but he keeps checking in case the leftovers evolved."""
LIMIT = 180

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
