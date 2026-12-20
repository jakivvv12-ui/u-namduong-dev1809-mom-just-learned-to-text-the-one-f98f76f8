import os

TEXT = (
    "HI SWEETIE, MOM HERE. THE CHICKEN COUPON EXPIRED. "
    "WAIT, IS THIS THE CHURCH GROUP? PLEASE PRAY FOR THE COUPON."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
