CALL = "SOL ends tomorrow at $64.20 \u2014 one catalyst does it: the post-FOMC bid rotates into high-beta alts, and once $63.10 breaks, short covering pours fuel on it."


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
