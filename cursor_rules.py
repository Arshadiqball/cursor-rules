"""Pick a Cursor rule for a file path."""
from __future__ import annotations
from pathlib import PurePosixPath

class Rules:
    def __init__(self) -> None:
        self.rules = [
            ("test_*.py", "Write the failing test first. Keep one behavior per test."),
            ("*.py", "Prefer the standard library. Do not swallow exceptions."),
            ("*.md", "Lead with the task the reader is trying to finish."),
        ]
    def pick(self, path: str) -> str:
        name = PurePosixPath(path.strip()).name
        if not name or ".." in PurePosixPath(path).parts:
            raise ValueError("relative file path required")
        for pattern, body in self.rules:
            if PurePosixPath(name).match(pattern):
                return body
        raise LookupError("no rule for that path")

def main() -> None:
    print(Rules().pick("pkg/app.py"))

if __name__ == "__main__":
    main()
