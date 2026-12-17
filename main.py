import os

ENTRY = "I didn't vanish; I saw the wind auditioning to turn me inside out, so I retired to a taxi and took up being dry."


def validate(entry):
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert "\n" not in entry, "entry must be one line"
    assert "http" not in entry.lower() and "www." not in entry.lower(), "no links"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
