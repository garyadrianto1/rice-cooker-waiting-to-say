import os

ENTRY = "Three cups when she stayed over, one cup since March. I don't ask. I just steam smaller now."


def output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main():
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    if not os.path.isfile(target):
        raise SystemExit("entry.txt was not created")
    with open(target, encoding="utf-8") as check_file:
        saved_text = check_file.read()
    if not saved_text.strip():
        raise SystemExit("entry.txt is empty")
    if not 1 <= len(saved_text) <= 140:
        raise SystemExit("entry.txt length is out of range")


if __name__ == "__main__":
    main()
