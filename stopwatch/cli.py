from __future__ import annotations
import argparse
from stopwatch.core import Stopwatch, format_hhmmss_ms
import sys

HELP = """
Commands:
  s      start / resume
  p      pause / stop
  l      lap
  r      reset (clears time & laps)
  t      show current time
  v      view laps
  q      quit
"""

def main():
    ap = argparse.ArgumentParser(description="Simple Stopwatch (CLI)")
    _ = ap.parse_args()

    sw = Stopwatch()
    print("⏱️  Stopwatch (CLI)")
    print(HELP.strip())

    while True:
        try:
            cmd = input("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if cmd == "s":
            sw.start()
            print("▶️  started")
        elif cmd == "p":
            sw.stop()
            print("⏸️  paused at", sw.elapsed_str())
        elif cmd == "l":
            lap_time = sw.lap()
            print("🏁 lap:", format_hhmmss_ms(lap_time), " (total:", sw.elapsed_str(), ")")
        elif cmd == "r":
            sw.reset()
            print("🔄 reset")
        elif cmd == "t":
            print("⏲️  time:", sw.elapsed_str(), "(running)" if sw.running else "(stopped)")
        elif cmd == "v":
            rows = sw.lap_table()
            if not rows:
                print("(no laps)")
            else:
                print("# |   LAP    |  TOTAL")
                print("--+----------+----------")
                for n, d, tot in rows:
                    print(f"{n:>2}| {d:>8} | {tot:>8}")
        elif cmd == "q":
            print("Bye!")
            break
        elif cmd == "h":
            print(HELP.strip())
        else:
            print("(unknown) type h for help")

if __name__ == "__main__":
    main()
