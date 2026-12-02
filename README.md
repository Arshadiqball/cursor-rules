# Cursor Rules

A small set of Cursor rules, and a picker that chooses the rule for the file you have open.

People look this up as `cursor rules github` when they want source code they can run, read, and change.

## Features

- Rules declare a glob and a body.
- A Python file gets the Python rule.
- A test file prefers the test rule.
- A path with no match is rejected.

## Quick start

```bash
python cursor_rules.py
python test_cursor_rules.py
```

## Example

```python
from cursor_rules import Rules
print(Rules().pick("app.py")[:12])
```

## How it fits together

Rules.pick() returns the body you would put in .cursor/rules for that path.

## Limits

These are starter rules, not a full style guide. Edit the text to match your repo.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
