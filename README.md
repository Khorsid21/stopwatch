# No external dependencies. Uses Python standard library.

# Python Stopwatch (CLI + GUI)

High-precision stopwatch built with Python stdlib:
- Start / Stop / Reset
- Laps (with per-lap and cumulative times)
- Export laps to CSV
- CLI and Tkinter GUI

## 1) Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt  # nothing to install, but keeps the workflow standard
