"""Entry: u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.

133 characters / 135 bytes, under the 200-character cap and inside
the champion byte band for this family.
"""

ENTRY = (
    "Sorry — at 06:30 you snoozed me 9 times, whispered 'one more "
    "minute' like a vow, so I believed you; your 08:12 train left "
    "without us."
)


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
