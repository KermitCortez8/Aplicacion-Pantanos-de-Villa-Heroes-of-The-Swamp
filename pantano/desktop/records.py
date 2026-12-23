"""Tiempos de vuelo en segundos, compatibles con las marcas enteras anteriores."""

import math

from pantano.resources import ROOT

RECORD = ROOT / "data" / "record.txt"


def centiseconds(seconds):
    return math.floor(seconds * 100 + 1e-7)


def score_time(seconds):
    return centiseconds(seconds) / 100


def clock_text(seconds):
    minutes, rest = divmod(centiseconds(seconds), 6000)
    return f"{minutes:02}:{rest // 100:02}.{rest % 100:02}"


def load_record(path):
    try:
        value = float(path.read_text(encoding="utf-8"))
        return score_time(value) if math.isfinite(value) and value > 0 else 0
    except (OSError, ValueError, OverflowError):
        return 0


def save_record(path, score):
    """Indica si el valor de la sesión se pudo guardar en disco."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"{score_time(score):.2f}", encoding="utf-8")
    except OSError:
        return False
    return True


class RecordBook:
    """Conserva la mejor marca de cada modo aunque falle la escritura en disco."""

    def __init__(self, flight_path):
        self.paths = {False: flight_path, True: flight_path.with_name("plataformas-marea.txt")}
        self.marks = {mode: (load_record(path), True) for mode, path in self.paths.items()}

    def finish(self, platforms, seconds):
        score = score_time(seconds)
        previous, _ = self.marks[platforms]
        better = score < previous if platforms else score > previous
        if score and (better or not previous):
            self.marks[platforms] = score, save_record(self.paths[platforms], score)
        return self.marks[platforms]
