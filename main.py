import os

# Toddler negotiation: a bedtime-story loophole, witnessed by Mr. Bear.
LINE = (
    "Deal: one more story, and if I fall asleep in it, it doesn't count. "
    "Mr. Bear saw, you owe me tomorrow!"
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
