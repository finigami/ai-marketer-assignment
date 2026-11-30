---
name: assignment-data
description: Download the data for the Geology AI Marketer assignment. Use when the user asks to pull, fetch or download the assignment data.
---

# assignment-data

Downloads the assignment data: three CSV files about newinjaipur.com's event pages.

1. Ask the user for the email address they applied with, if you do not already have it.
2. Run the script that sits next to this file:

   ```sh
   python3 <this skill's folder>/fetch.py <email> --out assignment-data
   ```

   On Windows, use `python` or `py` instead of `python3`.
3. Tell the user where the files were saved and how many rows each has.
   What the columns mean is in `DATA.md` at the root of the repo; it is also
   copied next to this file.

The script needs internet access and Python 3. Nothing to install.
If it reports an error, show the user the message exactly as printed.
