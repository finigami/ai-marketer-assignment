---
name: assignment-data
description: Download the data for the Geology AI Marketer assignment. Use when the user asks to pull, fetch or download the assignment data.
---

# assignment-data

Downloads the assignment dataset as a CSV.

1. Ask the user for the email address they applied with, if you do not already have it.
2. Run the script that sits next to this file:

   ```sh
   python3 <this skill's folder>/fetch.py <email> --out assignment-data.csv
   ```

   On Windows, use `python` or `py` instead of `python3`.
3. Tell the user where the file was saved and how many rows it has.

The script needs internet access and Python 3. Nothing to install.
If it reports an error, show the user the message exactly as printed.
