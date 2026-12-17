import os

# Houseplant's One-Line Complaint: the text message a houseplant
# sends after a week without water.
text = (
    "Day 7, no water. You charged your phone 14 times and watered "
    "the fake plant twice — I'm the real one, drafting my will in chlorophyll."
)

assert 1 <= len(text) <= 160, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
