#!/usr/bin/env python3
"""Find NSTC award winners by topic, discipline, and specialty."""

import argparse
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # Windows console defaults to Big5


ASSET = Path(__file__).resolve().parents[1] / "assets" / "winners.csv"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="Topic keywords; OR-matched, ranked by hits")
    parser.add_argument("--discipline", help="領域，例如：工程技術")
    parser.add_argument("--specialty", help="專長，例如：資訊工程(資訊)")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()

    if args.limit < 1:
        parser.error("--limit must be at least 1")

    terms = [term.casefold() for term in args.query if term.strip()]
    matches = []
    with ASSET.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            if args.discipline and args.discipline.casefold() not in row["學門"].casefold():
                continue
            if args.specialty and args.specialty.casefold() not in row["學門專長"].casefold():
                continue
            title = row["計畫名稱"].casefold()
            haystack = " ".join((title, row["學門"], row["學門專長"])).casefold()
            # OR match: any term hits. Scoring below ranks by how many/where, so a
            # near-miss on one keyword no longer drops an otherwise perfect row.
            if terms and not any(term in haystack for term in terms):
                continue
            score = sum(title.count(term) * 3 + haystack.count(term) for term in terms)
            matches.append((score, row))

    matches.sort(key=lambda match: (-match[0], -int(match[1]["獲獎年度"]), match[1]["計畫編號"]))
    if not matches:
        print("找不到符合條件的得獎計畫（關鍵詞為 OR 匹配，皆未命中）。請換個關鍵詞或放寬領域／專長。")
        return

    for _, row in matches[: args.limit]:
        plan_number = re.sub(r"\s+", "", row["計畫編號"])
        print(f"{plan_number}｜{row['計畫名稱']}")
        print(f"{row['獲獎年度']}｜{row['學門']}／{row['學門專長']}")
        print()


if __name__ == "__main__":
    main()
