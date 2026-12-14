import os

LINE = "Mom's chicken soup tastes like home because she toasts the ginger and garlic in chicken fat until the kitchen smells like a hug, then pretends the extra ladle of broth was an accident."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
