import os

os.makedirs("/output", exist_ok=True)

entry = "Meet the SitSaver: a chair that stands up every time you sit down, so you stay active, alert, and permanently out $499 — a chair that hates sitting, now seeking $2 million."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
