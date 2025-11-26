from __future__ import annotations
import time
import threading
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

def format_hhmmss_ms(seconds: float) -> str:
    ms = int((seconds - int(seconds)) * 1000)
    s = int(seconds) % 60
    m = (int(seconds) // 60) % 60
    h = int(seconds) // 3600
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"

@dataclass
class Stopwatch:
    _start: Optional[float] = field(default=None, init=False)
    _elapsed: float = field(default=0.0, init=False)
    _laps: List[float] = field(default_factory=list, init=False)
    # Use a re-entrant lock to allow nested locking (e.g., lap() -> elapsed)
    _lock: threading.RLock = field(default_factory=threading.RLock, init=False, repr=False)

    # ---- core controls ----
    def start(self) -> None:
        with self._lock:
            if self._start is None:
                self._start = time.perf_counter()

    def stop(self) -> None:
        with self._lock:
            if self._start is not None:
                self._elapsed += time.perf_counter() - self._start
                self._start = None

    def reset(self) -> None:
        with self._lock:
            self._start = None
            self._elapsed = 0.0
            self._laps.clear()

    # ---- time queries ----
    @property
    def running(self) -> bool:
        # No need to lock for a simple read; slight race is harmless
        return self._start is not None

    def _elapsed_unlocked(self) -> float:
        """Call only while holding _lock."""
        if self._start is None:
            return self._elapsed
        return self._elapsed + (time.perf_counter() - self._start)

    @property
    def elapsed(self) -> float:
        with self._lock:
            return self._elapsed_unlocked()

    def elapsed_str(self) -> str:
        return format_hhmmss_ms(self.elapsed)

    # ---- laps ----
    def lap(self) -> float:
        """Record a lap and return the lap delta."""
        with self._lock:
            now_elapsed = self._elapsed_unlocked()  # already holding the lock
            last = self._laps[-1] if self._laps else 0.0
            lap_time = now_elapsed - last
            self._laps.append(now_elapsed)
            return lap_time

    def laps(self) -> List[float]:
        """Return absolute elapsed times at each lap (not deltas)."""
        with self._lock:
            return list(self._laps)

    def lap_table(self) -> List[Tuple[int, str, str]]:
        """[(lap_no, lap_delta_str, total_elapsed_str), ...]"""
        rows: List[Tuple[int, str, str]] = []
        prev_total = 0.0
        for i, total in enumerate(self.laps(), start=1):
            delta = total - prev_total
            rows.append((i, format_hhmmss_ms(delta), format_hhmmss_ms(total)))
            prev_total = total
        return rows
