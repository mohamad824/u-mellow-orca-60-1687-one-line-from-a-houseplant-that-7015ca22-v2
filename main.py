import os

TEXT = "Water me Tuesday, forget me till Sunday, then rotate me toward the sun like that erases the drought. It doesn't. I'm keeping score in brown."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
