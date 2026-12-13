import os

LINE = (
    "Half a birthday cake at 3 a.m. \u2014 \u2018it\u2019s my birthday somewhere.\u2019 "
    "Tomorrow you\u2019ll tell the group chat the dog got into it. He was asleep. "
    "I watched him not do it."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
