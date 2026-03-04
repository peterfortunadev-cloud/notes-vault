from pathlib import Path
import subprocess


def run_command(command: list[str], *, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(command, cwd=cwd, check=True, text=True)


def main() -> None:
    repo_dir = Path(__file__).resolve().parent
    # Update the README index
    run_command(["python", "update_notes_index.py"], cwd=repo_dir)

    # Stage all files (including any new notes)
    run_command(["git", "add", "README.md", "*.md", "update_notes_index.py", "daily_sync.py"], cwd=repo_dir)

    # Check if there is anything to commit
    diff_result = subprocess.run(
        ["git", "diff", "--cached", "--quiet"],
        cwd=repo_dir,
    )
    if diff_result.returncode == 0:
        print("No changes to sync.")
        return

    run_command(["git", "commit", "-m", "Auto-sync notes"], cwd=repo_dir)
    run_command(["git", "push"], cwd=repo_dir)


if __name__ == "__main__":
    main()
