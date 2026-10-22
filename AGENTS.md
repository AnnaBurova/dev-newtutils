# Agent instructions

- Always respond in English, regardless of the language I use.
- Do not create commits unless I explicitly ask.
- Do not run tests under any circumstances for now.
Only run tests if I explicitly ask you to resume testing.
- If everything is already okay, leave it unchanged and simply tell me it is okay.
- Do not read, inspect, modify, move, delete, or otherwise touch `.bak` files.
- For public Python docstrings, write concise, professional documentation
suitable for maintainers and technical recruiters.
Keep meaningful behavioral context such as ordering, exact-type rules,
validation boundaries, mutation, and exit semantics.
Remove prose that only restates implementation or repeats the signature.
- Keep pytest test function names between `def` and the opening parenthesis to 60 symbols or fewer.
- Avoid semicolon punctuation in documentation, docstrings, comments, and source text.

## Running Python

Run Python commands under the `.venv314` virtual environment.
Do not assume that the bare `python` command works;
it may resolve to the WindowsApps execution alias and report that Python was not found.

```powershell
& D:\VS_Code\.venv314\Scripts\python.exe --version
& D:\VS_Code\.venv314\Scripts\python.exe -c "print('Hello')"
& D:\VS_Code\.venv314\Scripts\python.exe script.py
```
