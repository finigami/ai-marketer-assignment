#!/usr/bin/env python3
"""Download the data for the Geology AI Marketer assignment.

Usage:
    python3 fetch.py you@example.com
    python3 fetch.py you@example.com --out assignment-data.csv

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


def main():
    parser = argparse.ArgumentParser(description="Download the assignment data.")
    parser.add_argument("email", help="the email address you applied with")
    parser.add_argument("--out", default="assignment-data.csv", help="where to save the CSV")
    args = parser.parse_args()

    url = ENDPOINT + "?" + urllib.parse.urlencode({"email": args.email.strip()})
    req = urllib.request.Request(
        url,
        headers={"x-assignment-key": KEY, "user-agent": "ai-marketer-assignment/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        sys.exit(f"The server said no ({e.code}): {body}")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach the server: {e.reason}. Check your internet connection.")

    with open(args.out, "wb") as f:
        f.write(data)
    rows = max(data.count(b"\n") - 1, 0)
    print(f"Saved {rows} rows to {os.path.abspath(args.out)}")


if __name__ == "__main__":
    main()
