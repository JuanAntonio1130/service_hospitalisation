from pathlib import Path

IGNORE_DIRS = {'.git', '.cursor', '.idea', 'venv', '__pycache__'}
MAX_DEPTH = 6


def walk(path: Path, prefix: str = '', depth: int = 0, lines=None):
    if lines is None:
        lines = []
    if depth > MAX_DEPTH:
        return lines
    entries = sorted([p for p in path.iterdir() if p.name not in IGNORE_DIRS], key=lambda p: (not p.is_dir(), p.name.lower()))
    for idx, entry in enumerate(entries):
        connector = '└── ' if idx == len(entries) - 1 else '├── '
        lines.append(f\"{prefix}{connector}{entry.name}{'/' if entry.is_dir() else ''}\")
        if entry.is_dir():
            new_prefix = prefix + ('    ' if idx == len(entries) - 1 else '│   ')
            walk(entry, new_prefix, depth + 1, lines)
    return lines


if __name__ == '__main__':
    root = Path('.')
    for line in walk(root):
        print(line)

