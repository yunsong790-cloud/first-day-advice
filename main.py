import os

LINE = "On your first day, before you say you're done, open the thing you made and look at it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
