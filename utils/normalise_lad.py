import re

def normalise_lad(name):
    name = name.strip().lower()
    name = name.replace("&", "and")
    # "bristol, city of" -> "city of bristol"
    m = re.match(r"^(.*),\s*(city|county|royal borough) of$", name)
    if m:
        name = f"{m.group(2)} of {m.group(1)}"
    name = re.sub(r"[^a-z0-9 ]", "", name)   # strip punctuation
    return re.sub(r"\s+", " ", name)