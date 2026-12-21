#!/usr/bin/env python3
"""Catalog competitor fruit lists and add every missing catalog fruit to JSONL."""

from __future__ import annotations

import html
import json
import re
import ssl
import time
import unicodedata
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CATALOGS = DATA / "catalogs"
FRUITS_JSONL = DATA / "fruits.jsonl"
REPORT = DATA / "catalog_report.json"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
UA = "FruitInfoCatalog/1.0 (local research; educational)"
CTX = ssl.create_default_context()

HAVE_A_PLANT_FRUITS = {
    "Apple", "Apricots", "Asian Pears", "Avocado", "Banana", "Barbados Cherries",
    "Bitter Melon", "Black Crowberry", "Black Currants", "Black Nectar Plumcots",
    "Blackberries", "Blood Orange", "Blueberries", "Boysenberries", "Breadfruit",
    "Brown Turkey Figs", "Cactus", "Canary Melon", "Cantaloupe", "Cape Gooseberry",
    "Cara Cara Navel Orange", "Caribbean June Plum", "Carissa", "Casaba Melon",
    "Champagne Grapes", "Cherimoya", "Cherries (Sour)", "Cherries (Sweet)",
    "Chokecherries", "Clementine", "Coconut", "Concord Grapes", "Cotton Candy Grapes",
    "Crab Apples", "Cranberries", "Crenshaw Melon", "Custard Apple", "D’Agen Sugar Plums",
    "Date Plum", "Dates", "Durian", "Elderberries", "Feijoa", "Fresh Figs",
    "Galia Melon", "Golden Kiwifruit", "Granny Smith Apple", "Grapefruit", "Grapes",
    "Guava", "Honeycrisp Apples", "Honeydew Melon", "Huckleberry", "Jackfruit",
    "Jambolan", "Jujube", "Kaffir Limes", "Key Limes", "Kiwanos", "Kiwifruit",
    "Kumquat", "Kyoho Grapes", "Lemon", "Lime", "Loganberries", "Longan", "Loquat",
    "Lychee", "Mamey Sapote", "Mandarins", "Mango", "Mangosteen", "Maradol Papaya",
    "Mediterranean Medlar", "Medjool Dates", "Mulberries", "Muscadine Grapes",
    "Nectarine", "Olives", "Orange", "Papaya", "Passion Fruit", "Peach", "Pear",
    "Persian Melon", "Persimmon", "Pineapple", "Plantain", "Plum", "Pomegranate",
    "Prickly Pear", "Pummelo", "Quince", "Rainier Cherries", "Raspberries",
    "Red Banana", "Red Currants", "Rose Apple", "Salmonberry", "Sapodilla", "Sapote",
    "Seville Oranges", "Sharon Fruit", "Soursop", "South African Baby Pineapple",
    "Star Fruit", "Strawberries", "Strawberry Guava", "Strawberry Papayas",
    "Sugar Apple", "Surinam Cherries", "Tangerine", "Tomatillo", "Tomato",
    "Ugli Fruit", "Water Coconut", "Watermelon", "Wild Blueberries",
}

SKIP_JSONL_KEYS = {
    "citrus",
    "frozen fruit",
    "canned vegetables",
}

EXISTING_ALIASES = {
    "durian": "Durian",
    "mangosteen": "Mangosteen",
    "sapodilla": "Sapodilla",
    "chiku": "Sapodilla",
    "chico": "Sapodilla",
    "longan": "Longan",
    "cempedak": "Cempedak",
    "screwpine": "Screwpine",
    "pandanus": "Screwpine",
    "palmyra palm fruit": "Palmyra palm fruit",
    "palmyra": "Palmyra palm fruit",
    "ice apple": "Palmyra palm fruit",
    "palm": "Palmyra palm fruit",
    "palm fruit": "Palmyra palm fruit",
    "snake": "Snake fruit",
    "snake fruit": "Snake fruit",
    "salak": "Snake fruit",
    "dragon": "Dragon fruit",
    "dragon fruit": "Dragon fruit",
    "pitahaya": "Dragon fruit",
    "pitaya": "Dragon fruit",
    "soursop": "Soursop",
    "guanabana": "Soursop",
    "tamarillo": "Tamarillo",
    "giant granadilla": "Giant granadilla",
    "gac": "Gac fruit",
    "jackfruit": "Jackfruit",
    "egg": "Egg fruit",
    "canistel": "Egg fruit",
    "cupuacu": "Cupuaçu",
    "star apple": "Star apple",
    "caimito": "Star apple",
    "custard apple": "Custard apple",
    "sugar apple": "Custard apple",
    "sweetsop": "Custard apple",
    "rambutan": "Rambutan",
    "guava": "Guava",
    "papaya": "Papaya",
    "kwai muk": "Kwai muk",
    "lakoocha": "Kwai muk",
    "wild banana": "Wild banana",
    "strawberry": "Strawberry",
    "strawberries": "Strawberry",
    "pomegranate": "Pomegranate",
    "pink coconut": "Pink coconut",
    "coconut": "Pink coconut",
    "coconuts": "Pink coconut",
}

MERGE_ALIASES = {
    "acai": "acai",
    "kiwifruit": "kiwi",
    "kiwi fruit": "kiwi",
    "golden kiwifruit": "kiwi",
    "starfruit": "star",
    "star fruit": "star",
    "carambola": "star",
    "pummelo": "pomelo",
    "pummelos": "pomelo",
    "ugli": "ugli fruit",
    "ugli fruit": "ugli fruit",
    "black sapote": "black sapote",
    "blacksapote": "black sapote",
    "black currant": "blackcurrant",
    "black currants": "blackcurrant",
    "blackcurrants": "blackcurrant",
    "red currant": "redcurrant",
    "red currants": "redcurrant",
    "redcurrants": "redcurrant",
    "passionfruit": "passion",
    "passion fruit": "passion",
    "granadilla fruit": "granadilla",
    "sweet granadilla": "granadilla",
    "spanish lime": "mamoncillo",
    "genip": "mamoncillo",
    "quenepa": "mamoncillo",
    "java plum": "jambolan",
    "jambul": "jambolan",
    "indian gooseberry": "amla",
    "barbados cherry": "acerola",
    "barbados cherries": "acerola",
    "acerola barbados cherry": "acerola",
    "makrut lime": "kaffir lime",
    "kaffir limes": "kaffir lime",
    "muskmelon": "melon",
    "cantaloupe": "cantaloupe",
    "honeydew melon": "honeydew",
    "honeydew": "honeydew",
    "asian pears": "asian pear",
    "pears": "pear",
    "apricots": "apricot",
    "nectarines": "nectarine",
    "blueberries": "blueberry",
    "wild blueberries": "blueberry",
    "blackberries": "blackberry",
    "raspberries": "raspberry",
    "cranberries": "cranberry",
    "mulberries": "mulberry",
    "boysenberries": "boysenberry",
    "elderberries": "elderberry",
    "gooseberries": "gooseberry",
    "dates": "date",
    "medjool dates": "date",
    "figs": "fig",
    "fresh figs": "fig",
    "brown turkey figs": "fig",
    "grapes": "grape",
    "black grapes": "grape",
    "red grapes": "grape",
    "concord grapes": "grape",
    "cherries sweet": "cherry",
    "cherries sour": "sour cherry",
    "sweet cherry": "cherry",
    "mandarins": "mandarin",
    "mandarin oranges": "mandarin",
    "mandarin cuties halos": "mandarin",
    "tangerines": "tangerine",
    "oranges": "orange",
    "navel orange": "orange",
    "valencia orange": "orange",
    "lemons": "lemon",
    "limes": "lime",
    "grapefruits": "grapefruit",
    "pineapples": "pineapple",
    "mangoes": "mango",
    "papayas": "papaya",
    "guavas": "guava",
    "bananas": "banana",
    "bananas and plantain": "banana",
    "lychees rambutans and longans": "lychee",
    "cherimoya and atemoya": "cherimoya",
    "grapefruit and pomelo": "grapefruit",
    "prickly pear and nopales": "prickly pear",
    "prickly pears and nopales": "prickly pear",
    "zucchini and summer squash": "zucchini",
    "blackberries raspberries brambles": "blackberry",
    "brambles aka blackberries raspberries and more": "blackberry",
    "yellow mombin": "hog plum",
    "caja": "hog plum",
    "achachairu": "achacha",
    "jaboticaba": "jabuticaba",
    "jabotacaba": "jabuticaba",
    "feijoa": "feijoa",
    "pineapple guava": "feijoa",
    "cape gooseberry": "goldenberry",
    "physalis": "goldenberry",
    "ground cherries": "ground cherry",
    "sharon fruit": "persimmon",
    "japanese persimmon": "persimmon",
    "kiwano": "horned melon",
    "kiwanos": "horned melon",
    "african horned cucumber": "horned melon",
    "woodapple": "wood apple",
    "bael fruit": "bael",
    "june plum": "ambarella",
    "caribbean june plum": "ambarella",
    "golden apple": "ambarella",
    "otaheite apple": "ambarella",
    "wax jambu": "wax apple",
    "rose apple": "rose apple",
    "water apple": "water apple",
    "water coconut": "coconut",
    "maradol papaya": "papaya",
    "strawberry papayas": "papaya",
    "red banana": "banana",
    "plantains": "plantain",
    "table grape": "grape",
    "american pawpaw": "pawpaw",
    "paw paw": "pawpaw",
    "akebi": "akebia",
    "akebia": "akebia",
    "cupu acu": "cupuacu",
    "araza": "araza",
    "araza fruit": "araza",
    "abiu fruit": "abiu",
    "ackee fruit": "ackee",
    "canistel fruit": "egg fruit",
}


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30, context=CTX) as response:
        return json.loads(response.read().decode("utf-8"))


def strip_tags(value: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", value or "")).strip()


def slugify(name: str) -> str:
    text = unicodedata.normalize("NFKD", name)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "fruit"


def normalize(name: str) -> str:
    text = unicodedata.normalize("NFKD", name or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower().replace("&", " and ").replace("'", "")
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    text = re.sub(r"\bfruits?\b", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    if text in MERGE_ALIASES:
        text = MERGE_ALIASES[text]
    if text.endswith("ies") and text not in {"lychee"}:
        singular = text[:-3] + "y"
        if singular in MERGE_ALIASES:
            text = MERGE_ALIASES[singular]
    return text


def canonical_existing(name: str) -> str | None:
    key = normalize(name)
    if key in EXISTING_ALIASES:
        return EXISTING_ALIASES[key]
    return None


def pretty_name(name: str) -> str:
    return re.sub(r"\s+", " ", name).strip()


def add_entry(bucket: dict, name: str, source: str, url: str | None = None, scientific: str | None = None,
              family: str | None = None, description: str | None = None, image: str | None = None) -> None:
    display = pretty_name(name)
    if not display:
        return
    existing = canonical_existing(display)
    key = normalize(existing or display)
    if key == "star":
        display = "Star fruit"
    if not key or key in SKIP_JSONL_KEYS:
        if key in SKIP_JSONL_KEYS:
            bucket.setdefault(key, {
                "key": key,
                "name": display,
                "existingName": existing,
                "sources": {},
                "scientificName": scientific,
                "family": family,
                "description": description,
                "image": image,
                "skipJsonl": True,
            })
            bucket[key]["sources"][source] = url
        return
    item = bucket.setdefault(key, {
        "key": key,
        "name": existing or display,
        "existingName": existing,
        "sources": {},
        "scientificName": None,
        "family": None,
        "description": None,
        "image": None,
        "skipJsonl": False,
    })
    if existing:
        item["name"] = existing
        item["existingName"] = existing
    elif len(display) < len(item["name"]) and display.lower() == item["name"].lower():
        item["name"] = display
    item["sources"][source] = url
    if scientific and not item["scientificName"]:
        item["scientificName"] = scientific
    if family and not item["family"]:
        item["family"] = family
    if description and not item["description"]:
        item["description"] = description
    if image and not item["image"]:
        item["image"] = image


def parse_fruitlore(bucket: dict) -> list[str]:
    text = (CATALOGS / "fruitlore.html").read_text()
    names = []
    blocks = re.split(r'<div class="card-thumb-wrap"', text)[1:]
    for block in blocks:
        title_match = re.search(r'<a href="/fruits/([^"/]+)/"[^>]*>(.*?)</a>', block, re.S)
        desc_match = re.search(r'<p class="card-meta"[^>]*>(.*?)</p>', block, re.S)
        if not title_match:
            continue
        slug, title = title_match.group(1), strip_tags(title_match.group(2))
        desc = strip_tags(desc_match.group(1)) if desc_match else None
        file_match = re.search(r'commons.wikimedia.org/wiki/File:([^"]+)', block)
        image = None
        if file_match:
            image = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(
                urllib.parse.unquote(file_match.group(1))
            )
        names.append(title)
        add_entry(
            bucket,
            title,
            "FruitLore",
            f"https://fruitlore.com/fruits/{slug}/",
            description=desc,
            image=image,
        )
    return names


def parse_fruitsdex(bucket: dict) -> list[str]:
    text = (CATALOGS / "fruitsdex_sitemap.html").read_text()
    slugs = sorted(set(re.findall(r"https://fruitsdex.com/fruits/([a-z0-9-]+)", text)))
    names = []
    for slug in slugs:
        name = slug.replace("-", " ").title().replace(" And ", " and ")
        names.append(name)
        add_entry(bucket, name, "FruitsDex", f"https://fruitsdex.com/fruits/{slug}")
    return names


def parse_taamiberry(bucket: dict) -> list[str]:
    names = []
    sitemap = (CATALOGS / "taami_sitemap.html").read_text()
    slug_by_norm = {}
    for slug in re.findall(r"https://www.taamiberry.com/fruit/([a-z0-9-]+)", sitemap):
        slug_by_norm[normalize(slug.replace("-", " "))] = slug
    for i in range(1, 12):
        path = CATALOGS / f"taami_index_{i}.html"
        if not path.exists():
            continue
        html_text = path.read_text()
        for title, sci in re.findall(r"<h2[^>]*>(.*?)</h2>\s*<p[^>]*>(.*?)</p>", html_text, re.S):
            name = strip_tags(title)
            scientific = strip_tags(sci)
            names.append(name)
            slug = slug_by_norm.get(normalize(name), slugify(name))
            add_entry(
                bucket,
                name,
                "TaamiBerry",
                f"https://www.taamiberry.com/fruit/{slug}",
                scientific=scientific,
            )
    return names


def parse_frutopedia(bucket: dict) -> list[str]:
    text = (CATALOGS / "frutopedia.html").read_text()
    names = []
    blocks = re.findall(
        r"<h2[^>]*>\s*(.*?)\s*</h2>.*?Nome cient[^\n<:]*:\s*([^<\n]+).*?Fam[^\n<:]*:\s*([^<\n]+)",
        text,
        re.S | re.I,
    )
    if not blocks:
        titles = [strip_tags(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", text, re.S)]
        scis = [strip_tags(x) for x in re.findall(r"Nome cient[^<:]*:\s*([^<\n]+)", text, re.I)]
        fams = [strip_tags(x) for x in re.findall(r"Fam[^\n<:]*:\s*([^<\n]+)", text, re.I)]
        blocks = list(zip(titles, scis, fams))
    for title, sci, fam in blocks:
        name = strip_tags(title)
        if not name or name.lower().startswith("complete"):
            continue
        names.append(name)
        add_entry(
            bucket,
            name,
            "Frutopedia",
            f"https://frutopedia.com/en/fruit/{slugify(name)}",
            scientific=strip_tags(sci),
            family=strip_tags(fam),
        )
    return names


def parse_fruitsinfo(bucket: dict) -> list[str]:
    text = (CATALOGS / "fruitsinfo.html").read_text()
    items = re.findall(
        r'full-fruits-icon/[^"]+"[^>]*/><a href="(https://www\.fruitsinfo\.com/[^"]+)"[^>]*>(.*?)</a>',
        text,
    )
    names = []
    for url, title in items:
        name = strip_tags(title)
        names.append(name)
        add_entry(bucket, name, "FruitsInfo", url)
    return names


def parse_foodprint(bucket: dict) -> list[str]:
    text = (CATALOGS / "foodprint.html").read_text()
    links = sorted(set(re.findall(r'href="(https://foodprint.org/real-food/[^"]+/)"', text)))
    names = []
    grouped = {
        "bananas": ["Banana", "Plantain"],
        "brambles-aka-blackberries-raspberries-and-more": ["Blackberry", "Raspberry"],
        "cherimoya-atemoya": ["Cherimoya", "Atemoya"],
        "citrus": ["Citrus"],
        "grapefruit-and-pomelo": ["Grapefruit", "Pomelo"],
        "lychees-rambutans-longans": ["Lychee", "Rambutan", "Longan"],
        "prickly-pears-and-nopales": ["Prickly pear"],
        "zucchini-and-summer-squash": ["Zucchini"],
    }
    for url in links:
        slug = url.rstrip("/").split("/")[-1]
        names.append(slug.replace("-", " "))
        parts = grouped.get(slug, [slug.replace("-", " ").title()])
        for part in parts:
            add_entry(bucket, part, "FoodPrint", url)
    return names


def parse_freshie(bucket: dict) -> list[str]:
    text = (CATALOGS / "freshie.html").read_text()
    names = [strip_tags(x) for x in re.findall(r"<h3[^>]*>(.*?)</h3>", text, re.S)]
    names = [n for n in names if n and "adjusting the filters" not in n.lower()]
    parent_map = {
        "Bartlett pear": "Pear",
        "Anjou pear": "Pear",
        "Bosc pear": "Pear",
        "Fuji apple": "Apple",
        "Granny Smith apple": "Apple",
        "Honeycrisp apple": "Apple",
        "Gala apple": "Apple",
        "Bing cherry": "Cherry",
        "Rainier cherry": "Cherry",
        "Yellow peach": "Peach",
        "White peach": "Peach",
        "Japanese plum": "Plum",
        "Mandarin (Cuties / Halos)": "Mandarin",
        "Navel orange": "Orange",
        "Valencia orange": "Orange",
        "Honeydew melon": "Honeydew",
        "Table grape": "Grape",
        "Kiwifruit": "Kiwi",
    }
    for name in names:
        add_entry(bucket, parent_map.get(name, name), "Freshie", "https://freshiefruit.com/varieties/")
    return names


def parse_haveaplant(bucket: dict) -> tuple[list[str], list[str]]:
    all_items = [line.strip() for line in (CATALOGS / "haveaplant_az.txt").read_text().splitlines() if line.strip()]
    fruits = [name for name in all_items if name in HAVE_A_PLANT_FRUITS]
    parent_map = {
        "Apricots": "Apricot",
        "Asian Pears": "Asian pear",
        "Barbados Cherries": "Acerola",
        "Black Currants": "Blackcurrant",
        "Blackberries": "Blackberry",
        "Blueberries": "Blueberry",
        "Wild Blueberries": "Blueberry",
        "Boysenberries": "Boysenberry",
        "Brown Turkey Figs": "Fig",
        "Fresh Figs": "Fig",
        "Cara Cara Navel Orange": "Orange",
        "Seville Oranges": "Orange",
        "Caribbean June Plum": "Ambarella",
        "Champagne Grapes": "Grape",
        "Concord Grapes": "Grape",
        "Cotton Candy Grapes": "Grape",
        "Kyoho Grapes": "Grape",
        "Muscadine Grapes": "Grape",
        "Cherries (Sour)": "Sour cherry",
        "Cherries (Sweet)": "Cherry",
        "Rainier Cherries": "Cherry",
        "Crab Apples": "Crab apple",
        "Cranberries": "Cranberry",
        "D’Agen Sugar Plums": "Plum",
        "Golden Kiwifruit": "Kiwi",
        "Kiwifruit": "Kiwi",
        "Granny Smith Apple": "Apple",
        "Honeycrisp Apples": "Apple",
        "Kaffir Limes": "Kaffir lime",
        "Key Limes": "Lime",
        "Kiwanos": "Horned melon",
        "Loganberries": "Loganberry",
        "Mandarins": "Mandarin",
        "Maradol Papaya": "Papaya",
        "Strawberry Papayas": "Papaya",
        "Medjool Dates": "Date",
        "Dates": "Date",
        "Mulberries": "Mulberry",
        "Raspberries": "Raspberry",
        "Red Banana": "Banana",
        "Red Currants": "Redcurrant",
        "Sharon Fruit": "Persimmon",
        "South African Baby Pineapple": "Pineapple",
        "Strawberries": "Strawberry",
        "Pummelo": "Pomelo",
        "Water Coconut": "Coconut",
        "Cactus": "Prickly pear",
    }
    for name in fruits:
        slug = slugify(name)
        add_entry(
            bucket,
            parent_map.get(name, name),
            "Have A Plant",
            f"https://fruitsandveggies.org/fruits-and-veggies/{slug}/",
        )
    return all_items, fruits


def parse_fncd(bucket: dict) -> tuple[list[str], list[str]]:
    text = (CATALOGS / "fncd.html").read_text()
    crops = re.findall(r">([^<]{2,80}?)\s*\((\d+)\)", text)
    names = [name.strip() for name, _count in crops]
    fruit_crops = [name for name in names if "rootstock" not in name.lower()]
    parent_map = {
        "Acerola/Barbados Cherry": "Acerola",
        "Banana/Plantain": "Banana",
        "Carambola": "Star fruit",
        "Cactus Pear": "Prickly pear",
        "Canistel": "Egg fruit",
        "Pitahaya": "Dragon fruit",
        "Pitanga": "Surinam cherry",
        "Genip/Quenepa/Spanish Lime": "Mamoncillo",
        "Paw Paw": "Pawpaw",
        "Pummelo": "Pomelo",
        "Kiwifruit": "Kiwi",
        "Sugar Apple": "Custard apple",
    }
    for name in fruit_crops:
        add_entry(bucket, parent_map.get(name, name), "FNCD", "https://www.fruitandnutlist.org/")
        if name == "Banana/Plantain":
            add_entry(bucket, "Plantain", "FNCD", "https://www.fruitandnutlist.org/")
    return names, fruit_crops


def parse_fruitguides(bucket: dict) -> list[str]:
    text = (CATALOGS / "fruitguides_archive.html").read_text(errors="replace")
    names = [strip_tags(x) for x in re.findall(r"<h3[^>]*>(.*?)</h3>", text, re.S)]
    sitemap = (CATALOGS / "fruitguides_sitemap.xml.html").read_text()
    urls = {}
    for loc in re.findall(r"<loc>(https://fruitguides.com/[^<]+)</loc>", sitemap):
        slug = loc.rstrip("/").split("/")[-1]
        urls[normalize(slug.replace("-", " "))] = loc
    parent_map = {
        "Açaí": "Acai",
        "Blackberries": "Blackberry",
        "Blueberries": "Blueberry",
        "Nectarines": "Nectarine",
        "Pears": "Pear",
        "Starfruit": "Star fruit",
        "Black grapes": "Grape",
        "Red grapes": "Grape",
        "Grapes": "Grape",
        "Sugar apple": "Custard apple",
        "Kiwi": "Kiwi",
    }
    for name in names:
        mapped = parent_map.get(name, name)
        add_entry(bucket, mapped, "FruitGuides", urls.get(normalize(mapped), "https://fruitguides.com/all"))
    return names


def parse_orangepippin(bucket: dict) -> dict:
    counts = {
        "Apples": 801,
        "Crab-apples": 75,
        "Pears": 92,
        "Plums": 75,
        "Cherries": 263,
        "Flowering cherries": 81,
        "Apricots": 15,
        "Peaches": 24,
    }
    add_entry(bucket, "Apple", "Orange Pippin", "https://www.orangepippin.com/")
    add_entry(bucket, "Crab apple", "Orange Pippin", "https://www.orangepippin.com/")
    add_entry(bucket, "Pear", "Orange Pippin", "https://www.orangepippin.com/")
    add_entry(bucket, "Plum", "Orange Pippin", "https://www.orangepippin.com/")
    add_entry(bucket, "Cherry", "Orange Pippin", "https://www.orangepippin.com/")
    add_entry(bucket, "Apricot", "Orange Pippin", "https://www.orangepippin.com/")
    add_entry(bucket, "Peach", "Orange Pippin", "https://www.orangepippin.com/")
    return counts


def empty_nutrition() -> dict:
    keys = [
        "calories", "energy", "carbohydrates", "naturalSugars", "dietaryFiber", "protein",
        "totalFat", "saturatedFat", "monounsaturatedFat", "polyunsaturatedFat", "transFat",
        "cholesterol", "waterContent", "vitaminA", "vitaminB1", "vitaminB2", "vitaminB3",
        "vitaminB5", "vitaminB6", "vitaminB7", "vitaminB9", "vitaminB12", "vitaminC",
        "vitaminD", "vitaminE", "vitaminK", "calcium", "iron", "magnesium", "phosphorus",
        "potassium", "sodium", "zinc", "copper", "manganese", "selenium", "fluoride",
        "iodine", "glycemicIndex", "glycemicLoad", "antioxidants", "carotenoids",
        "polyphenols", "organicAcids",
    ]
    data = {key: None for key in keys}
    data["serving"] = "per 100 g edible portion"
    data["source"] = "No complete public nutrition table was verified for this fruit in the current research pass"
    return data


def commons_image(name: str) -> str | None:
    query = urllib.parse.urlencode({
        "action": "query",
        "generator": "search",
        "gsrsearch": f"{name} fruit",
        "gsrlimit": 1,
        "gsrnamespace": 6,
        "prop": "imageinfo",
        "iiprop": "url",
        "format": "json",
    })
    try:
        payload = fetch_json("https://commons.wikimedia.org/w/api.php?" + query)
    except Exception:
        return None
    pages = (payload.get("query") or {}).get("pages") or {}
    for page in pages.values():
        infos = page.get("imageinfo") or []
        if infos and infos[0].get("url"):
            return infos[0]["url"]
    return None


def source_links(item: dict) -> list[dict]:
    order = [
        "FruitLore", "FruitsDex", "TaamiBerry", "Frutopedia", "FruitsInfo",
        "FoodPrint", "FruitGuides", "Freshie", "Have A Plant", "FNCD", "Orange Pippin",
    ]
    links = []
    for name in order:
        url = item["sources"].get(name)
        if url:
            links.append({"name": name, "url": url})
    return links


def make_record(item: dict, fruit_id: str, image: str) -> dict:
    name = item["name"]
    slug = slugify(name)
    scientific = item.get("scientificName")
    family = item.get("family")
    genus = scientific.split()[0] if scientific else None
    species = " ".join(scientific.split()[:2]) if scientific else None
    description = item.get("description") or f"{name} is listed in the public fruit catalogs checked for this library."
    links = source_links(item)
    first_url = links[0]["url"] if links else "https://fruitlore.com/fruits/"
    aka = scientific or "Catalog fruit"
    taste = description
    how = "Not available from current research"
    return {
        "basicInformation": {
            "fruitId": fruit_id,
            "fruitName": name,
            "scientificName": scientific,
            "commonNames": [name],
            "slug": slug,
            "shortDescription": description,
            "fullDescription": description,
            "mainImage": image,
            "thumbnailImage": image,
            "galleryImages": [image],
            "fruitCategory": "Fruit",
            "fruitFamily": family,
            "fruitGenus": genus,
            "fruitSpecies": species,
            "fruitType": "Fruit",
            "origin": None,
            "nativeRegion": None,
            "season": None,
            "availability": None,
            "status": "published",
            "gbifId": None,
            "gbifUrl": None,
            "kewUrl": None,
        },
        "physicalCharacteristics": {
            "shape": None, "size": None, "averageWeight": None, "length": None, "width": None,
            "skinColor": None, "fleshColor": None, "texture": None, "taste": taste, "aroma": None,
            "seedType": None, "numberOfSeeds": None, "seedColor": None, "seedSize": None,
            "edibleParts": None, "peelEdibility": None, "peelThickness": None,
            "ripenessIndicators": None, "shelfLife": None,
        },
        "nutritionalInformation": empty_nutrition(),
        "healthInformation": {
            "mainHealthBenefits": "General fruit nutrition only. This site does not give medical advice.",
            "antioxidantProperties": None, "digestiveHealthBenefits": None, "heartHealthBenefits": None,
            "immuneSystemBenefits": None, "skinHealthBenefits": None, "eyeHealthBenefits": None,
            "boneHealthBenefits": None, "hydrationBenefits": None, "dietaryFiberBenefits": None,
            "potentialAllergies": "Fruit allergy is possible; stop eating if a reaction occurs.",
            "possibleSideEffects": None,
            "consumptionPrecautions": "Eat ripe fruit. Check the original source before relying on a health claim.",
            "recommendedServingSize": "About 100 g, or one typical piece",
            "researchReferences": [link["url"] for link in links],
        },
        "fruitVarieties": [{
            "varietyId": f"VAR-{fruit_id}-01",
            "varietyName": name,
            "varietyImage": image,
            "scientificName": scientific,
            "origin": None, "skinColor": None, "fleshColor": None, "taste": taste, "texture": None,
            "averageWeight": None, "size": None, "seedCharacteristics": None, "season": None,
            "growingRegions": None, "specialCharacteristics": None,
            "description": "No named cultivar was recorded in the current research pass. This variety record uses the fruit's general characteristics.",
        }],
        "growingAndCultivation": {
            "plantType": None, "plantHeight": None, "climate": None, "temperature": None,
            "soilType": None, "soilPh": None, "waterRequirements": None, "sunlightRequirements": None,
            "growingSeason": None, "plantingSeason": None, "floweringPeriod": None,
            "fruitingPeriod": None, "harvestingSeason": None, "timeToFruit": None,
            "propagationMethod": None, "majorProducingCountries": None, "majorProducingStates": None,
            "fertilizerRequirements": None, "commonPests": None, "commonDiseases": None,
            "harvestingTechniques": None, "postHarvestHandling": None,
        },
        "storageAndConsumption": {
            "howToSelect": None, "howToIdentifyRipeFruit": None, "howToRipen": None, "howToStore": None,
            "refrigerationRequirements": None, "roomTemperatureStorage": None, "shelfLife": None,
            "freezingInstructions": None, "washingInstructions": None, "peelingInstructions": None,
            "cuttingInstructions": None, "rawConsumption": None, "cookedConsumption": None,
            "dryingMethods": None,
        },
        "culinaryUses": {
            "popularRecipes": None, "fruitJuices": None, "smoothies": None, "desserts": None,
            "salads": None, "jamsAndJellies": None, "pickles": None, "driedFruit": None,
            "traditionalDishes": None, "foodPairings": None, "beverageUses": None,
        },
        "geographicInformation": {
            "countryOfOrigin": None, "nativeCountries": None, "growingCountries": None,
            "producingCountries": None, "exportingCountries": None, "importingCountries": None,
            "growingRegions": None, "producingStates": None, "seasonalAvailabilityByCountry": None,
            "harvestCalendar": None, "localNames": [name], "regionalNames": [name],
        },
        "multilingualInformation": {
            "englishName": name, "hindiName": None, "gujaratiName": None, "marathiName": None,
            "tamilName": None, "teluguName": None, "bengaliName": None, "kannadaName": None,
            "malayalamName": None, "punjabiName": None, "spanishName": None, "frenchName": None,
            "germanName": None, "arabicName": None, "chineseName": None, "japaneseName": None,
            "portugueseName": None, "russianName": None,
        },
        "historyAndInterestingFacts": {
            "history": None, "etymology": None, "culturalSignificance": None, "traditionalUses": None,
            "funFacts": [description] if item.get("description") else None,
            "rareVarieties": None, "recordBreakingFacts": None, "commercialImportance": None,
            "economicImportance": None, "environmentalImpact": None, "sustainabilityInformation": None,
        },
        "seoInformation": {
            "seoTitle": f"{name} fruit information",
            "metaDescription": description,
            "metaKeywords": [name, scientific or name, "fruit info"],
            "focusKeyword": name.lower(),
            "secondaryKeywords": [name],
            "canonicalUrl": f"/fruits/{slug}",
            "ogTitle": f"{name} | Fruit Info",
            "ogDescription": description,
            "ogImage": image,
            "imageAltText": name,
            "schemaMarkup": "Fruit",
            "relatedFruits": [],
            "faqQuestions": [f"Where is {name} listed?"],
            "faqAnswers": ["This fruit is listed in the public catalogs checked for Fruit Info."],
        },
        "dataManagement": {
            "dataSource": "Public fruit catalogs listed in readme.md. Nutrition and tasting notes stay empty until a verified source is added.",
            "sourceUrl": first_url,
            "sourceReferenceId": fruit_id,
            "verificationStatus": "catalog_listed",
            "verifiedBy": "Fruit Info catalog pass",
            "lastVerifiedDate": "2026-12-21",
            "createdAt": NOW,
            "updatedAt": NOW,
            "publishedAt": NOW,
            "status": "published",
            "featured": False,
            "popularityScore": 20,
            "sourceLinks": links,
        },
        "advancedWebsiteFeatures": {
            "fruitComparison": True, "nutritionCalculator": True, "seasonalFruitCalendar": True,
            "fruitDiscovery": True, "fruitIdentification": True, "relatedFruits": [],
            "similarFruits": [], "recommendedFruits": [], "userFavorites": False,
            "searchTags": [name, scientific or name, "catalog"],
            "filterAttributes": ["catalog"],
            "fruitRatings": None, "viewCount": 0,
        },
        "card": {
            "name": name,
            "aka": aka,
            "tags": ["catalog"],
            "image": image,
            "taste": taste,
            "how": how,
            "source": links[0]["name"] + " catalog" if links else "Public fruit catalog",
            "sourceUrl": first_url,
        },
    }


def merge_source_links(record: dict, item: dict) -> None:
    existing = record.setdefault("dataManagement", {}).setdefault("sourceLinks", [])
    seen = {(link.get("name"), link.get("url")) for link in existing}
    for link in source_links(item):
        key = (link["name"], link["url"])
        if key not in seen:
            existing.append(link)
            seen.add(key)
    refs = record.setdefault("healthInformation", {}).setdefault("researchReferences", [])
    for link in source_links(item):
        if link["url"] not in refs:
            refs.append(link["url"])


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text().splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def main() -> None:
    bucket: dict = {}
    fruitlore = parse_fruitlore(bucket)
    fruitsdex = parse_fruitsdex(bucket)
    taami = parse_taamiberry(bucket)
    frutopedia = parse_frutopedia(bucket)
    fruitsinfo = parse_fruitsinfo(bucket)
    foodprint = parse_foodprint(bucket)
    freshie = parse_freshie(bucket)
    have_all, have_fruits = parse_haveaplant(bucket)
    fncd_all, fncd_fruit = parse_fncd(bucket)
    fruitguides = parse_fruitguides(bucket)
    pippin = parse_orangepippin(bucket)

    records = load_jsonl(FRUITS_JSONL)
    by_name = {row["basicInformation"]["fruitName"]: row for row in records}
    used_slugs = {row["basicInformation"]["slug"] for row in records}
    next_id = max(int(row["basicInformation"]["fruitId"].split("-")[1]) for row in records) + 1

    matched_existing = []
    added = []
    skipped = []
    for key, item in sorted(bucket.items(), key=lambda pair: pair[1]["name"].lower()):
        if item.get("skipJsonl"):
            skipped.append(item["name"])
            continue
        existing_name = item.get("existingName") or canonical_existing(item["name"])
        if existing_name and existing_name in by_name:
            merge_source_links(by_name[existing_name], item)
            matched_existing.append(existing_name)
            continue
        if item["name"] in by_name:
            merge_source_links(by_name[item["name"]], item)
            matched_existing.append(item["name"])
            continue
        image = item.get("image") or commons_image(item["name"]) or "https://commons.wikimedia.org/wiki/Special:FilePath/Fruit_stall_in_Barcelona_market.jpg"
        if not item.get("image"):
            time.sleep(0.05)
        fruit_id = f"FRT-{next_id:03d}"
        next_id += 1
        record = make_record(item, fruit_id, image)
        slug = record["basicInformation"]["slug"]
        if slug in used_slugs:
            slug = f"{slug}-{fruit_id.lower()}"
            record["basicInformation"]["slug"] = slug
            record["seoInformation"]["canonicalUrl"] = f"/fruits/{slug}"
        used_slugs.add(slug)
        records.append(record)
        by_name[record["basicInformation"]["fruitName"]] = record
        added.append(record["basicInformation"]["fruitName"])

    records.sort(key=lambda row: row["basicInformation"]["fruitName"].lower())
    write_jsonl(FRUITS_JSONL, records)

    report = {
        "generatedAt": NOW,
        "jsonlFruitCount": len(records),
        "addedCount": len(added),
        "existingKept": 26,
        "matchedExistingCatalogHits": sorted(set(matched_existing)),
        "skippedGroupedEntries": skipped,
        "unionCatalogKeys": len([item for item in bucket.values() if not item.get("skipJsonl")]),
        "sites": {
            "FruitLore": {"url": "https://fruitlore.com/fruits/", "count": len(fruitlore), "unit": "catalog fruits"},
            "FruitsDex": {"url": "https://fruitsdex.com/", "count": len(fruitsdex), "unit": "fruit pages", "note": "Homepage claims 105 fruits. /fruits/ returned 404; the sitemap lists 105 fruit pages."},
            "FoodPrint": {"url": "https://foodprint.org/eating-sustainably/real-food-encyclopedia/fruits/", "count": len(foodprint), "unit": "encyclopedia entries"},
            "Frutopedia": {"url": "https://frutopedia.com/en/fruits", "count": len(frutopedia), "unit": "A-Z fruits", "note": "Homepage claims 117 species."},
            "TaamiBerry": {"url": "https://www.taamiberry.com/fruits", "count": len(taami), "unit": "fruit profiles"},
            "FruitsInfo": {"url": "https://www.fruitsinfo.com/full-list-of-fruits.html", "count": len(fruitsinfo), "unit": "full-list entries"},
            "FruitGuides": {"url": "https://fruitguides.com/all", "count": len(fruitguides), "unit": "archived catalog fruits", "note": "Live HTTPS failed from this environment. Count comes from the 22 Nov 2025 archive of /all and the matching sitemap fruit pages."},
            "Freshie": {"url": "https://freshiefruit.com/varieties/", "count": len(freshie), "unit": "culinary varieties", "note": "Freshie indexes 37 varieties, not 37 unique species."},
            "Have A Plant": {"url": "https://fruitsandveggies.org/fruits-and-veggies/", "produceCount": len(have_all), "fruitCount": len(have_fruits), "unit": "A-Z produce items, with fruit items counted separately"},
            "FNCD": {"url": "https://www.fruitandnutlist.org/", "cropCount": len(fncd_all), "fruitAndNutCropsExcludingRootstocks": len(fncd_fruit), "unit": "cultivar crops"},
            "Orange Pippin": {"url": "https://www.orangepippin.com/", "varietyCounts": pippin, "unit": "tree-fruit varieties"},
            "RFCI": {"url": "https://www.rarefruit.org/", "count": 0, "note": "Tampa Bay chapter site is a club calendar, not a fruit catalog."},
            "GBIF": {"url": "https://www.gbif.org/", "count": None, "note": "Taxonomy database, not a fruit catalog."},
            "Kew POWO": {"url": "https://powo.science.kew.org/", "count": None, "note": "Plant taxonomy database, not a fruit catalog."},
            "USDA FoodData Central": {"url": "https://fdc.nal.usda.gov/", "count": None, "note": "Nutrition database, not a fruit catalog."},
            "FAO": {"url": "https://www.fao.org/", "count": None, "note": "Agriculture agency, not a fruit catalog."},
            "ICMR-NIN": {"url": "https://www.nin.res.in/", "count": None, "note": "Nutrition research institute, not a fruit catalog."},
        },
        "addedFruits": added,
    }
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "jsonlFruitCount": len(records),
        "addedCount": len(added),
        "unionCatalogKeys": report["unionCatalogKeys"],
        "fruitlore": len(fruitlore),
        "fruitsdex": len(fruitsdex),
        "taami": len(taami),
        "frutopedia": len(frutopedia),
        "fruitsinfo": len(fruitsinfo),
        "foodprint": len(foodprint),
        "freshie": len(freshie),
        "havePlantProduce": len(have_all),
        "havePlantFruits": len(have_fruits),
        "fncdCrops": len(fncd_all),
        "fruitguides": len(fruitguides),
    }, indent=2))


if __name__ == "__main__":
    main()
