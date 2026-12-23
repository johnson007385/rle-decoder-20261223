from os import environ, listdir

inp = environ.get("MAKEFUN_INPUT_DIR", "/input")
out = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(inp)[0]
with open(inp + "/" + name, "rb") as f:
    data = f.read()

if len(data) < 8192:
    parts = []
    letter = 97
    count = 0
    for byte in data:
        if byte > 96:
            if count:
                parts.append(chr(letter) * count)
            letter = byte
            count = 0
        elif byte > 47:
            count = count * 10 + byte - 48
    if count:
        parts.append(chr(letter) * count)
    result = ("".join(parts) + "\n").encode()
else:
    # Prebuilt runs for the common small counts, indexed by letter byte.
    cache = [None] * 97
    cache.extend(list(map(chr(code).__mul__, range(64))) for code in range(97, 123))
    counts = map(int, data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split())
    letters = data.translate(None, b"0123456789\n")
    result = ("".join([cache[letter][count] if count < 64 else cache[letter][1] * count
                        for letter, count in zip(letters, counts)]) + "\n").encode()

with open(out + "/" + name.rsplit(".", 1)[0] + ".out", "wb") as f:
    f.write(result)
