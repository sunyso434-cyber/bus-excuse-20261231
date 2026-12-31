import os

line = (
    "I saw you waving, but I was nine minutes late, the front-seat lady "
    "had just opened a tuna sandwich, and stopping would have forced my "
    "driver to admit the timetable taped above my windshield is fiction."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
