"""Daily weather summary for the sensor demo project."""
import csv

def load_rows(path):
    """Read the raw sensor CSV into a list of dicts."""
    with open(path) as f:
        return list(csv.DictReader(f))

def load_env(path=".env"):
    """Read KEY=VALUE pairs from an environment file into a dict.

    Blank lines and lines starting with '#' are ignored; surrounding
    quotes around values are stripped. os.environ is not modified.
    """
    env = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            if key.startswith("export "):
                key = key[len("export "):].strip()
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            env[key] = value
    return env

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
