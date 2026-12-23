import os

# Winner of a 5-variant pairwise self-judge (both sides considered):
# concrete $46k anchor + export-control catalyst + perfection/despair contrast
# beat revenue/buyback, capex-compression, compute-compounding and
# crowded-vs-abandoned positioning variants on conviction and memorability.
LINE = (
    "Bitcoin beats AI stocks over the next 12 months: AI is priced for "
    "perfection while export controls squeeze its supply chain, and "
    "Bitcoin at $46k is priced for despair."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 180"
