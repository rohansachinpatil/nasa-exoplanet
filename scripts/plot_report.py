"""Plot locally exported EXOTIC photometry; does not fit a transit."""
import argparse
import csv
import math
from pathlib import Path


def read_report(path):
    """Read rows using the EXOTIC DATE,DIFF,ERR,DETREND_1,DETREND_2 header."""
    fields = None
    points = []
    for raw in Path(path).read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if line.startswith("#DATE,"):
            fields = next(csv.reader([line[1:]]))
            fields = [field.strip() for field in fields]
            if fields[:3] != ["DATE", "DIFF", "ERR"]:
                raise ValueError("Unexpected EXOTIC report columns")
        elif line and not line.startswith("#") and fields:
            values = next(csv.reader([line]))
            if len(values) != len(fields):
                raise ValueError("Malformed photometry row")
            row = dict(zip(fields, map(float, values)))
            factor = row.get("DETREND_2", 1.0)
            t, f, e = row["DATE"], row["DIFF"], row["ERR"]
            if not all(math.isfinite(v) for v in (t, f, e, factor)):
                raise ValueError("Non-finite photometry value")
            if factor <= 0 or e <= 0 or f <= 0:
                raise ValueError("Non-positive flux, uncertainty or baseline")
            points.append((t, f / factor, e / factor))
    if not points:
        raise ValueError("No photometry rows found")
    return sorted(points)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--midtime", required=True, type=float, help="Mid-transit BJD TDB")
    parser.add_argument("--duration-days", type=float, help="Optional fitted duration")
    parser.add_argument("--output", type=Path, default=Path("lightcurve.png"))
    args = parser.parse_args()
    if not math.isfinite(args.midtime):
        parser.error("Midtime must be finite")
    if args.duration_days is not None and (
        not math.isfinite(args.duration_days) or args.duration_days <= 0
    ):
        parser.error("Duration must be finite and positive")
    import matplotlib.pyplot as plt

    t, f, e = zip(*read_report(args.report))
    hours = [(time - args.midtime) * 24 for time in t]
    fig, ax = plt.subplots(figsize=(10, 5))
    if args.duration_days is not None:
        half_hours = args.duration_days * 12
        ax.axvspan(-half_hours, half_hours, alpha=0.15, label="Fitted duration")
    ax.axhline(1, linestyle="--", color="gray", label="Unity baseline")
    ax.errorbar(hours, f, yerr=e, fmt=".", color="black", ecolor="gray",
                label=f"{len(t)} retained measurements")
    ax.set(xlabel="Hours relative to mid-transit (BJD TDB)",
           ylabel="Baseline-corrected relative flux", title="EXOTIC photometry")
    ax.legend()
    fig.tight_layout()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
