import os

LINE = (
    "Bitcoin beats AI stocks over the next 12 months: AI is priced for "
    "perfection while export controls squeeze its supply chain, and "
    "Bitcoin at $46k is priced for despair."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

assert 1 <= len(LINE) <= 180, len(LINE)
