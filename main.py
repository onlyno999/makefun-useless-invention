import os

LINE = "Introducing the Solar-Powered Flashlight: it only works in direct sunlight, charges for six hours, and dies the second you actually need it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
