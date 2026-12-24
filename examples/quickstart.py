#!/usr/bin/env python3
"""YouTube video search: takes a few pages and saves them as CSV (one row an item, nested fields as columns like author.name).

    python3 quickstart.py 'meteor shower' --pages 2          # the price, nothing is called
    python3 quickstart.py 'meteor shower' --pages 2 --yes    # runs it

youtube.videos.search, $0.001 a call; errors are not charged. Python 3.9 or later, standard library only. --english also puts the messages of
dataxapi.py in English.
"""

from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal
from pathlib import Path

from dataxapi import Api, ApiError, cell, need_key

SOURCE = "gh-youtube-api"
SIGN_UP = f"https://dataxapi.com/signin/?button={SOURCE}"
ENDPOINT = "youtube.videos.search"
PARAM = "query"
PRICE = Decimal("0.001")  # today's price: https://dataxapi.com/apis/youtube/videos/search/?ref=gh-youtube-api


def flatten(item: dict, prefix: str = "") -> dict:
    row = {}
    for key, value in item.items():
        name = f"{prefix}{key}"
        if isinstance(value, dict) and not prefix:
            row.update(flatten(value, name + "."))
        elif isinstance(value, list):
            row[name] = ", ".join(str(v) for v in value if not isinstance(v, (dict, list)))
        elif not isinstance(value, dict):
            row[name] = value
    return row


def main() -> None:
    parser = argparse.ArgumentParser(description="YouTube video search")
    parser.add_argument(PARAM, help="search terms")
    parser.add_argument("--pages", type=int, default=1, help="how many pages, one call each")
    parser.add_argument("--out", default="youtube.csv")
    parser.add_argument("--yes", action="store_true", help="make the calls (without it: only the price)")
    parser.add_argument("--english", action="store_true", help="messages of dataxapi.py in English")
    args = parser.parse_args()

    print(f"{args.pages} pages: at most {args.pages} calls, ${PRICE * args.pages}. Errors are not charged.")
    if not args.yes:
        print("Add --yes to run it.")
        return
    need_key(SIGN_UP)

    api, rows, cursor = Api(SOURCE), [], None
    for page in range(args.pages):
        try:
            answer = api.call(ENDPOINT, **{PARAM: getattr(args, PARAM)}, cursor=cursor)
        except ApiError as error:
            print(f"Page {page + 1} did not come: {error} (not charged; what came before is saved)", file=sys.stderr)
            break
        data = answer.get("data") or {}
        rows += [flatten(item) for item in data.get("items") or ([data["item"]] if data.get("item") else [])]
        cursor = (answer.get("page") or {}).get("next_cursor")
        if not cursor:
            break

    columns = list(dict.fromkeys(key for row in rows for key in row))
    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows({k: cell(v) for k, v in row.items()} for row in rows)
    print(f"{args.out}: {len(rows)} items, {api.calls} calls, ${api.charged} charged.")


if __name__ == "__main__":
    main()
