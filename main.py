import os

# Lighthouse keeper last message entry: writes the entry text to entry.txt.
# Final version v5.

ENTRY = "Final entry. Wind northeast, sea moderate, one ship passing at 2 a.m. that slowed—actually slowed—near the point, the way they did when I was young. Maybe they saw the light. Maybe they saw me. I waved from the gallery like a fool of 70. If anyone asks what I kept it for: that. The slowing. Everything else is in the log, in numbers, where feelings can't embarrass us."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
