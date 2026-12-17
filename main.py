import os

ENTRY = "Sorry, page 9 was me: I read your resignation twice and could not print goodbye. Mr Patel, holding page 8, says your 9:04 taxi can go without it."

assert ENTRY.isascii()
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 200
assert ENTRY.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
    f.write(ENTRY)
