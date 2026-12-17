import os

ENTRY = (
    "Formula: {Their page} loses people at {exact step} - I filmed the {seconds} fix\n"
    "Example: Your pricing page loses mobile users at the trial button - I filmed the 40-second fix"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
