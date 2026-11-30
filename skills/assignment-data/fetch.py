#!/usr/bin/env python3
"""Download the data for the Geology AI Marketer assignment.

Usage:
    python3 fetch.py you@example.com
    python3 fetch.py you@example.com --out assignment-data

Saves three CSV files into the --out folder. What is in each one is described
in DATA.md at the root of the repo.

Use the email address you applied with. Needs only Python 3, nothing to install.
"""
import argparse
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

ENDPOINT = "https://www.getgeology.com/api/assignment/data"
KEY = "geo-am-2026-7f3k9q"
FILES = ["gsc-events", "ga-event-pages", "ga-event-actions"]


def fetch(email, name):
    url = ENDPOINT + "?" + urllib.parse.urlencode({"email": email, "file": name})
    req = urllib.request.Request(
        url,
        headers={"x-assignment-key": KEY, "user-agent": "ai-marketer-assignment/1.1"},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        sys.exit(f"The server said no ({e.code}): {body}")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach the server: {e.reason}. Check your internet connection.")


def main():
    parser = argparse.ArgumentParser(description="Download the assignment data.")
    parser.add_argument("email", help="the email address you applied with")
    parser.add_argument("--out", default="assignment-data", help="folder to save the CSV files in")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    for name in FILES:
        data = fetch(args.email.strip(), name)
        path = os.path.join(args.out, name + ".csv")
        with open(path, "wb") as f:
            f.write(data)
        rows = max(data.count(b"\n") - 1, 0)
        print(f"Saved {rows} rows to {os.path.abspath(path)}")


if __name__ == "__main__":
    main()
