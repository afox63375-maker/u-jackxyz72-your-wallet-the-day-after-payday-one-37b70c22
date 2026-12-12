"""Write one honest wallet line for the make.fun bounty."""

import os


LINE = (
    "Payday I held $2,314 and tipped like a CEO; 26 hours later rent ($1,400), "
    "Mom's 'small loan' ($300) and a $74 burrito order left me guarding "
    "$2.63 and one bus token like heirlooms."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
