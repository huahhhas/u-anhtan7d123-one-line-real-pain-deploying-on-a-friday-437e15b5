#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — writes one funny line."""
import os

LINE = (
    "I pushed to prod at 4:59 p.m. Friday; by 5:07 prod pushed back, "
    "and my weekend became the rollback plan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
