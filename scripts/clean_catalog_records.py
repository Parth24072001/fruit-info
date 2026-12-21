#!/usr/bin/env python3
"""Merge duplicate catalog names and fill missing fruit photos from Wikipedia."""

from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRUITS = ROOT / "data" / "fruits.jsonl"
UA = "FruitInfoCatalog/1.0 (local research; educational)"

CANONICAL = {
    "Apples": "Apple",
    "Avocados": "Avocado",
    "Bread": "Breadfruit",
    "Clementines": "Clementine",
    "Cucumbers": "Cucumber",
    "Currants": "Currant",
    "Kiwis": "Kiwi",
    "Kumquats": "Kumquat",
    "Miracle": "Miracle fruit",
    "Olives": "Olive",
    "Passion": "Passion fruit",
    "Pawpaws": "Pawpaw",
    "Persimmons": "Persimmon",
    "Plums": "Plum",
    "Pomegranates": "Pomegranate",
    "Pumpkins": "Pumpkin",
    "Quinces": "Quince",
    "Tomatillos": "Tomatillo",
    "Cherries": "Cherry",
    "Melons": "Melon",
    "Peaches": "Peach",
    "Tomatoes": "Tomato",
    "Surinam Cherries": "Surinam cherry",
    "Apricot And Pubescent-Skinned Prunophora Hybrids": "Apricot",
    "Plum And Interspecific Hybrids": "Plum",
    "Cherry - Sweet": "Cherry",
    "Cherry - Tart": "Sour cherry",
}


def load_rows() -> list[dict]:
    return [json.loads(line) for line in FRUITS.read_text().splitlines() if line.strip()]


def write_rows(rows: list[dict]) -> None:
    FRUITS.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def merge_links(target: dict, source: dict) -> None:
    links = target.setdefault("dataManagement", {}).setdefault("sourceLinks", [])
    seen = {(item.get("name"), item.get("url")) for item in links}
    for item in source.get("dataManagement", {}).get("sourceLinks") or []:
        key = (item.get("name"), item.get("url"))
        if key not in seen:
            links.append(item)
            seen.add(key)


def wiki_image(title: str) -> str | None:
    if not title:
        return None
    url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(title.replace(" ", "_"))
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=8) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception:
        return None
    image = payload.get("originalimage") or payload.get("thumbnail") or {}
    src = image.get("source")
    if src and "wikimedia.org" in src:
        return src.split("?")[0]
    return None


def set_image(record: dict, image: str) -> None:
    record["basicInformation"]["mainImage"] = image
    record["basicInformation"]["thumbnailImage"] = image
    record["basicInformation"]["galleryImages"] = [image]
    record["seoInformation"]["ogImage"] = image
    record["card"]["image"] = image
    for variety in record.get("fruitVarieties") or []:
        variety["varietyImage"] = image


def main() -> None:
    rows = load_rows()
    by_name = {row["basicInformation"]["fruitName"]: row for row in rows}
    merged = []
    for row in rows:
        name = row["basicInformation"]["fruitName"]
        canonical = CANONICAL.get(name)
        if canonical and canonical in by_name and canonical != name:
            merge_links(by_name[canonical], row)
            merged.append(name)
            continue
        if canonical and canonical not in by_name:
            row["basicInformation"]["fruitName"] = canonical
            row["basicInformation"]["slug"] = canonical.lower().replace(" ", "-")
            row["card"]["name"] = canonical
            row["multilingualInformation"]["englishName"] = canonical
            by_name[canonical] = row
        merged_keep = row
        by_name[merged_keep["basicInformation"]["fruitName"]] = merged_keep

    kept = []
    seen = set()
    for row in rows:
        name = row["basicInformation"]["fruitName"]
        if name in CANONICAL and CANONICAL[name] != name and CANONICAL[name] in by_name:
            continue
        if name in seen:
            continue
        seen.add(name)
        kept.append(row)

    filled = 0
    for row in kept:
        image = row["basicInformation"].get("mainImage") or ""
        if "Fruit_stall_in_Barcelona" not in image:
            continue
        candidates = [
            row["basicInformation"]["fruitName"],
            (row["basicInformation"].get("scientificName") or "").split("(")[0].strip(),
        ]
        found = None
        for candidate in candidates:
            if not candidate:
                continue
            found = wiki_image(candidate)
            if found:
                break
        if found:
            set_image(row, found)
            filled += 1
        if filled and filled % 25 == 0:
            print(f"filled {filled}", flush=True)

    kept.sort(key=lambda row: row["basicInformation"]["fruitName"].lower())
    write_rows(kept)
    remaining = sum(
        1
        for row in kept
        if "Fruit_stall_in_Barcelona" in (row["basicInformation"].get("mainImage") or "")
    )
    print(json.dumps({
        "mergedAway": merged,
        "jsonlFruitCount": len(kept),
        "wikipediaImagesFilled": filled,
        "remainingFallbackImages": remaining,
    }, indent=2))


if __name__ == "__main__":
    main()
