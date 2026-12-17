import os

ENTRY = "Mix 90g coarse coffee (breadcrumb size) with 720g cold water, cover, steep 14 hours, strain, dilute 1:2 with water; secret: never squeeze grounds, squeezing releases bitterness."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
