"""Core logic for Yaku. Pure Python standard library: no network, no cloud, no uploads."""
import argparse
import csv
from dataclasses import dataclass


@dataclass
class Reading:
    timestamp: str
    soil_moisture_pct: float
    upstream_lps: float    # canal flow entering the segment, litres/second
    downstream_lps: float  # canal flow leaving the segment, litres/second


def load_readings(path):
    """Load sensor CSV and normalize explicitly labeled flow columns to L/s."""
    with open(path, newline="", encoding="utf-8") as f:
        for delimiter in (",", ";"):
            f.seek(0)
            rows = csv.DictReader(f, delimiter=delimiter)
            names = set(rows.fieldnames or [])
            if not names:
                return []
            if not {"timestamp", "soil_moisture_pct"} <= names:
                continue
            for unit, divisor in (("lps", 1), ("lpm", 60)):
                upstream = f"upstream_{unit}"
                downstream = f"downstream_{unit}"
                if {upstream, downstream} <= names:
                    return [
                        Reading(row["timestamp"], float(row["soil_moisture_pct"]),
                                float(row[upstream]) / divisor,
                                float(row[downstream]) / divisor)
                        for row in rows
                    ]
    raise ValueError(
        "Expected timestamp, soil_moisture_pct, and a matching upstream/downstream "
        "flow pair (both _lps or both _lpm) in a comma- or semicolon-delimited CSV."
    )


def irrigation_plan(readings, threshold=30.0, minutes_per_pct=4.0, max_minutes=120.0):
    """Irrigate when soil moisture is below `threshold` (%).

    Duration grows with the deficit (minutes_per_pct per missing percentage point),
    capped at max_minutes so the soil is never flooded.
    """
    plan = []
    for r in readings:
        if r.soil_moisture_pct < threshold:
            deficit = threshold - r.soil_moisture_pct
            plan.append((r.timestamp, min(deficit * minutes_per_pct, max_minutes)))
    return plan


def leak_alerts(readings, tolerance=0.15):
    """Alert when downstream flow is more than `tolerance` (fraction) below upstream."""
    alerts = []
    for r in readings:
        if r.upstream_lps <= 0:
            continue
        loss = (r.upstream_lps - r.downstream_lps) / r.upstream_lps
        if loss > tolerance:
            alerts.append((r.timestamp, loss,
                           f"{r.timestamp}: {loss:.0%} of the water entering this canal segment "
                           f"does not arrive downstream. A leak is possible. "
                           f"Suggest the Assembly organise a faina to inspect and repair it."))
    return alerts


def main(argv=None):
    p = argparse.ArgumentParser(description="Yaku: irrigation timing and canal-leak alerts (offline).")
    p.add_argument("csv", help="path to readings CSV")
    p.add_argument("--threshold", type=float, default=30.0, help="soil moisture %% below which to irrigate")
    p.add_argument("--tolerance", type=float, default=0.15, help="allowed fractional flow loss")
    a = p.parse_args(argv)
    readings = load_readings(a.csv)
    print("== Irrigation plan ==")
    for ts, minutes in irrigation_plan(readings, a.threshold):
        print(f"{ts}: irrigate for {minutes:.0f} minutes")
    print("== Canal alerts ==")
    alerts = leak_alerts(readings, a.tolerance)
    for *_, msg in alerts:
        print(msg)
    if not alerts:
        print("No leaks detected.")


if __name__ == "__main__":
    main()
