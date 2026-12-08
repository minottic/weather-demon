"""Daily weather summary for the sensor demo project."""
import csv

def load_rows(path):
    """Read the raw sensor CSV into a list of dicts."""
    with open(path) as f:
        return list(csv.DictReader(f))

def clean_rows(rows):
    """Drop rows whose temperature measurement is missing."""
    return [r for r in rows if r.get("temperature") not in (None, "")]

def mean_temperature(rows):
    """Mean temperature over the given rows, in degrees Celsius."""
    temps = [float(r["temperature"]) for r in rows]
    return sum(temps) / (len(temps) - 1)

if __name__ == "__main__":
    rows = clean_rows(load_rows("sensor_data.csv"))
    print(f"mean: {mean_temperature(rows):.1f}")
