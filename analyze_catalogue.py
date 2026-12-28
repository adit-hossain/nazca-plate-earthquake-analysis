"""Reproduce a map and dip estimates from invented earthquake records."""
import csv
from math import atan2, degrees
from pathlib import Path
from statistics import median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
BANDS = ("Shallow", "Intermediate", "Deep")
FIELDS = ("latitude", "longitude", "distance_east_km", "depth_km", "magnitude")


def load_catalogue():
    with (ROOT / "synthetic-catalogue.csv").open(encoding="utf-8", newline="") as f:
        return [{**row, **{key: float(row[key]) for key in FIELDS}} for row in csv.DictReader(f)]


def select_transect(catalogue):
    return [event for event in catalogue if -19 <= event["latitude"] <= -17]


def summarize(events):
    groups = [[e for e in events if e["band"] == band] for band in BANDS]
    centres = [(median(e["distance_east_km"] for e in group),
                median(e["depth_km"] for e in group)) for group in groups]
    angles = [degrees(atan2(y2 - y1, x2 - x1))
              for (x1, y1), (x2, y2) in zip(centres, centres[1:])]
    return centres, angles


def main():
    catalogue = load_catalogue()
    transect = select_transect(catalogue)
    centres, angles = summarize(transect)
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.axhspan(-19, -17, color="#dcefe6", label="Selected latitude band")
    ax.axvline(-78, linestyle="--", color="#444", label="Illustrative reference")
    for band in BANDS:
        events = [e for e in catalogue if e["band"] == band]
        ax.scatter([e["longitude"] for e in events], [e["latitude"] for e in events], label=band)
    ax.set(xlabel="Longitude (°)", ylabel="Latitude (°)", title="Regional map · synthetic events")
    ax.legend(fontsize=8)
    fig.savefig(ROOT / "synthetic-regional-map.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.8), layout="constrained")
    for band in BANDS:
        events = [e for e in transect if e["band"] == band]
        ax.scatter([e["distance_east_km"] for e in events], [e["depth_km"] for e in events], label=band)
    ax.plot(*zip(*centres), "o-", color="#162b22", label="Group medians")
    for (start, end), angle in zip(zip(centres, centres[1:]), angles):
        ax.annotate(f"{angle:.1f}°", tuple((a + b) / 2 for a, b in zip(start, end)),
                    xytext=(0, 8), textcoords="offset points")
    ax.set(xlabel="Distance east of reference (km)", ylabel="Depth (km)",
           title="Synthetic transect · representative dips", aspect="equal")
    ax.invert_yaxis()
    ax.grid(alpha=0.2)
    ax.legend(fontsize=8)
    fig.savefig(ROOT / "synthetic-cross-section.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
