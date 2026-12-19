import os

TEXT = "PardonMe turns panicked morning voice notes into crisp, funny late-to-work texts before you even reach the sidewalk. Dictate what really happened, pick a subtle or bold rewrite, add one tap of traffic proof, and export straight to SMS, Slack, or Teams with a live ETA. Built-in widgets track your monthly excuse streak and suggest wild specifics like getting stuck behind a guy wheeling a six-foot plaster lobster through the lobby revolving door. Download PardonMe and arrive charmingly late."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
