import os

ENTRY = (
    "Sorry I'm late: my alarm resigned, my keys are in witness "
    "protection, and Monday just promoted my snooze button to CEO.\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
