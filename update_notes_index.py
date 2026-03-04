from pathlib import Path


def regenerate_readme() -> None:
    repo_dir = Path(__file__).resolve().parent
    note_files = sorted(
        f
        for f in repo_dir.iterdir()
        if f.is_file() and f.suffix.lower() == ".md" and f.name.lower() != "readme.md"
    )

    lines = [
        "# Notes folder",
        "",
        "This repository mirrors the `notes/` folder in the workspace. Here are the current markdown notes you can open or edit directly on GitHub:",
        "",
    ]

    if note_files:
        for note in note_files:
            summary = "<no summary>"
            try:
                text = note.read_text(encoding="utf-8").strip()
                if text:
                    summary = text.splitlines()[0]
            except Exception:
                pass
            lines.append(f"- [{note.stem}]({note.name}) — {summary}")
    else:
        lines.append("*(no notes yet)*")

    lines.extend([
        "",
        "## Keeping this updated",
        "",
        "Every day a cron job runs `daily_sync.py`, which refreshes this list, commits any changes, and pushes to GitHub so everything stays live.",
    ])

    readme_path = repo_dir / "README.md"
    readme_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    regenerate_readme()
