---
paths:
  - "sensor_data.csv"
---

# Raw data is read-only

`sensor_data.csv` is raw sensor data. Never modify it.

- Do not edit, append to, delete, reformat or overwrite this file, by any means (Edit/Write tools, shell redirection, sed, scripts, pandas `to_csv`, etc.).
- Do not "clean" it in place: missing values (e.g. empty temperature cells) are part of the raw record and must stay as they are.
- If data needs cleaning or transforming, do it in code at load time, or write the result to a new file (e.g. `sensor_data_clean.csv`).
