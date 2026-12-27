"""Write the one-line entry for the make.fun song-on-repeat bounty.

The line names a real song, a concrete play count, and the replay moment.
"""

ENTRY = (
    "Daft Punk's 'One More Time,' 312 plays in one winter: I kept rewinding "
    "the final chorus to hear it ask again, then obeyed like it paid my rent."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
