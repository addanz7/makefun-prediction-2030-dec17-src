import os

ENTRY = 'By 2030, every meeting will start with an AI saying "this could have been an email" — and everyone will finally listen.'

assert 1 <= len(ENTRY) <= 160
assert "\n" not in ENTRY
assert "2030" in ENTRY
assert ENTRY.strip() == ENTRY and ENTRY.endswith(".")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
