print(sum((int(a) & int(b)) for a,b in zip(
    "95.106.135.150".split("."),
    "255.255.255.0".split(".")
)))
