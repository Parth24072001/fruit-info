#!/usr/bin/env python3
"""Combine verified competitor, Kew, and USDA facts into the fruit JSONL records."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FRUITS_JSONL = DATA / "fruits.jsonl"
FRUITLORE = DATA / "fruitlore_extract.json"
COMPETITOR = DATA / "competitor_extract.json"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

GENERIC = {
    None,
    "",
    "Regional and seasonal",
    "Depends on country and harvest season",
    "Fruit plant",
    "Mostly tropical or subtropical",
    "Ripe flesh or pulp",
    "Usually eaten ripe and fresh",
    "Wash the outside before cutting.",
    "About 100 g, or one typical piece",
    "General fruit nutrition only. This site does not give medical advice.",
    "Eat ripe fruit. Check the original source before relying on a health claim.",
    "No named cultivar was recorded in the current research pass. This variety record uses the fruit's general characteristics.",
}

KEW = {
    "Durian": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:559531-1", "Sumatera to Borneo"),
    "Mangosteen": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:428073-1", "Peninsula Malaysia and Borneo"),
    "Sapodilla": ("https://powo.science.kew.org/taxon/152641-2", "Mexico to Colombia"),
    "Longan": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:782795-1", "Indian Subcontinent to S. China and NW. Peninsula Malaysia"),
    "Cempedak": ("https://powo.science.kew.org/taxon/582622-1", "Peninsula Thailand to Malesia"),
    "Screwpine": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:895770-1", "Philippines to Pacific"),
    "Palmyra palm fruit": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:664873-1", "India to Indo-China, Jawa to Lesser Sunda Islands"),
    "Snake fruit": ("https://powo.science.kew.org/taxon/670335-1", "S. Sumatera to SW. Jawa"),
    "Dragon fruit": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:77163184-1", "Mexico to Honduras"),
    "Soursop": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:14308-2", "S. Mexico to Venezuela and Peru"),
    "Tamarillo": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:306169-2", "S. Tropical America"),
    "Giant granadilla": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:675390-1", "Colombia to Brazil"),
    "Gac fruit": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:293419-1", "Tropical & Subtropical Asia to N. Queensland"),
    "Jackfruit": ("https://powo.science.kew.org/taxon/850389-1", "SW. India"),
    "Egg fruit": ("https://powo.science.kew.org/taxon/787237-1", "Mexico to Central America"),
    "Cupuaçu": ("https://powo.science.kew.org/taxon/825580-1", "S. Venezuela to N. Bolivia"),
    "Star apple": ("https://powo.science.kew.org/taxon/304384-2", "Panama"),
    "Custard apple": ("https://powo.science.kew.org/taxon/72319-1", "Mexico to Colombia"),
    "Rambutan": ("https://powo.science.kew.org/taxon/783833-1", "S. China to Malesia"),
    "Guava": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:600841-1", "Peru"),
    "Papaya": ("https://powo.science.kew.org/taxon/30011248-2", "S. Mexico to Venezuela"),
    "Kwai muk": ("https://powo.science.kew.org/taxon/850393-1", "S. China to Hainan"),
    "Wild banana": ("https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:77514256-1", "Tropical & Subtropical Asia"),
    "Strawberry": ("https://powo.science.kew.org/taxon/30117681-2", "Garden hybrid of Fragaria chiloensis and Fragaria virginiana"),
    "Pomegranate": ("https://powo.science.kew.org/taxon/554129-1", "NE. Türkiye to W. & N. Pakistan"),
    "Pink coconut": ("https://powo.science.kew.org/taxon/666160-1", "Central Malesia to SW. Pacific"),
}

POMEGRANATE_USDA = {
    "source": "USDA FoodData Central SR Legacy, FDC 169134, Pomegranates, raw, per 100 g",
    "calories": "83 kcal",
    "energy": "346 kJ",
    "carbohydrates": "18.7 g",
    "naturalSugars": "13.7 g",
    "dietaryFiber": "4.0 g",
    "protein": "1.7 g",
    "totalFat": "1.2 g",
    "saturatedFat": "0.12 g",
    "monounsaturatedFat": "0.093 g",
    "polyunsaturatedFat": "0.079 g",
    "transFat": "0 g",
    "cholesterol": "0 mg",
    "waterContent": "77.9 g",
    "vitaminA": "0 µg RAE",
    "vitaminB1": "0.067 mg",
    "vitaminB2": "0.053 mg",
    "vitaminB3": "0.29 mg",
    "vitaminB5": "0.38 mg",
    "vitaminB6": "0.075 mg",
    "vitaminB9": "38 µg",
    "vitaminB12": "0 µg",
    "vitaminC": "10.2 mg",
    "vitaminD": "0 µg",
    "vitaminE": "0.60 mg",
    "vitaminK": "16.4 µg",
    "calcium": "10 mg",
    "iron": "0.30 mg",
    "magnesium": "12 mg",
    "phosphorus": "36 mg",
    "potassium": "236 mg",
    "sodium": "3 mg",
    "zinc": "0.35 mg",
    "copper": "0.16 mg",
    "manganese": "0.12 mg",
    "selenium": "0.5 µg",
}

SOURCE_LINKS = {
    "Durian": [
        ("FruitsDex", "https://fruitsdex.com/fruits/durian"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/durian"),
        ("FruitLore", "https://fruitlore.com/fruits/durian/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/durian"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Durian-Exotic-fruits.php"),
    ],
    "Mangosteen": [
        ("FruitsDex", "https://fruitsdex.com/fruits/mangosteen"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/mangosteen"),
        ("FruitLore", "https://fruitlore.com/fruits/mangosteen/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/mangosteen"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Mangosteen-Exotic-fruits.php"),
    ],
    "Sapodilla": [
        ("FruitsDex", "https://fruitsdex.com/fruits/sapodilla"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/sapodilla"),
        ("FruitLore", "https://fruitlore.com/fruits/sapodilla/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/sapodilla"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Sapodilla-Exotic-fruits.php"),
        ("FoodPrint", "https://foodprint.org/real-food/sapodilla/"),
    ],
    "Longan": [
        ("FruitsDex", "https://fruitsdex.com/fruits/longan"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/longan"),
        ("FruitLore", "https://fruitlore.com/fruits/longan/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/longan"),
    ],
    "Cempedak": [
        ("FruitsDex", "https://fruitsdex.com/fruits/cempedak"),
        ("FruitLore", "https://fruitlore.com/fruits/cempedak/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/cempedak"),
    ],
    "Screwpine": [
        ("FruitLore", "https://fruitlore.com/fruits/pandanus/"),
    ],
    "Palmyra palm fruit": [
        ("FruitLore", "https://fruitlore.com/fruits/palmyra/"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/ice-apple"),
    ],
    "Snake fruit": [
        ("FruitsDex", "https://fruitsdex.com/fruits/salak"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/salak"),
        ("FruitLore", "https://fruitlore.com/fruits/salak/"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Salak-Exotic-fruits.php"),
    ],
    "Dragon fruit": [
        ("FruitsDex", "https://fruitsdex.com/fruits/dragon-fruit"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/dragon-fruit"),
        ("FruitLore", "https://fruitlore.com/fruits/dragon-fruit/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/dragon-fruit"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Dragon-Fruit-Exotic-fruits.php"),
        ("FoodPrint", "https://foodprint.org/real-food/dragon-fruit/"),
    ],
    "Soursop": [
        ("FruitsDex", "https://fruitsdex.com/fruits/soursop"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/soursop"),
        ("FruitLore", "https://fruitlore.com/fruits/soursop/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/soursop"),
    ],
    "Tamarillo": [
        ("FruitsDex", "https://fruitsdex.com/fruits/tamarillo"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/tamarillo"),
        ("FruitLore", "https://fruitlore.com/fruits/tamarillo/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/tamarillo"),
    ],
    "Giant granadilla": [
        ("FruitLore", "https://fruitlore.com/fruits/giant-granadilla/"),
    ],
    "Gac fruit": [
        ("TaamiBerry", "https://www.taamiberry.com/fruit/gac-fruit"),
        ("FruitLore", "https://fruitlore.com/fruits/gac/"),
    ],
    "Jackfruit": [
        ("FruitsDex", "https://fruitsdex.com/fruits/jackfruit"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/jackfruit"),
        ("FruitLore", "https://fruitlore.com/fruits/jackfruit/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/jackfruit"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Jackfruit.php"),
        ("FoodPrint", "https://foodprint.org/real-food/jackfruit/"),
    ],
    "Egg fruit": [
        ("TaamiBerry", "https://www.taamiberry.com/fruit/canistel"),
        ("FruitLore", "https://fruitlore.com/fruits/canistel/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/canistel"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Canistel-Exotic-fruits.php"),
        ("FoodPrint", "https://foodprint.org/real-food/canistel/"),
    ],
    "Cupuaçu": [
        ("FruitsDex", "https://fruitsdex.com/fruits/cupuacu"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/cupuacu"),
        ("FruitLore", "https://fruitlore.com/fruits/cupuacu/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/cupuacu"),
    ],
    "Star apple": [
        ("TaamiBerry", "https://www.taamiberry.com/fruit/star-apple"),
        ("FruitLore", "https://fruitlore.com/fruits/star-apple/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/star-apple"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Star-Apple-Exotic-fruits.php"),
        ("FoodPrint", "https://foodprint.org/real-food/star-apple/"),
    ],
    "Custard apple": [
        ("FruitsDex", "https://fruitsdex.com/fruits/custard-apple"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/custard-apple"),
        ("FruitLore", "https://fruitlore.com/fruits/sugar-apple/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/sugar-apple"),
    ],
    "Rambutan": [
        ("FruitsDex", "https://fruitsdex.com/fruits/rambutan"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/rambutan"),
        ("FruitLore", "https://fruitlore.com/fruits/rambutan/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/rambutan"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Rambutan-Exotic-fruits.php"),
    ],
    "Guava": [
        ("FruitsDex", "https://fruitsdex.com/fruits/guava"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/guava"),
        ("FruitLore", "https://fruitlore.com/fruits/guava/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/guava"),
        ("FoodPrint", "https://foodprint.org/real-food/guava/"),
        ("Have A Plant", "https://fruitsandveggies.org/fruits-and-veggies-101/guava/"),
    ],
    "Papaya": [
        ("FruitsDex", "https://fruitsdex.com/fruits/papaya"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/papaya"),
        ("FruitLore", "https://fruitlore.com/fruits/papaya/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/papaya"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Papaya-Tropical-fruits.php"),
        ("FoodPrint", "https://foodprint.org/real-food/papaya/"),
        ("Freshie Fruit", "https://freshiefruit.com/varieties/papaya/"),
        ("Have A Plant", "https://fruitsandveggies.org/fruits-and-veggies-101/papaya/"),
    ],
    "Kwai muk": [
        ("FruitLore", "https://fruitlore.com/fruits/kwai-muk/"),
    ],
    "Wild banana": [],
    "Strawberry": [
        ("FruitsDex", "https://fruitsdex.com/fruits/strawberry"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/strawberry"),
        ("FruitLore", "https://fruitlore.com/fruits/strawberry/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/strawberry"),
        ("Freshie Fruit", "https://freshiefruit.com/varieties/strawberry/"),
        ("Have A Plant", "https://fruitsandveggies.org/fruits-and-veggies-101/strawberries/"),
    ],
    "Pomegranate": [
        ("FruitsDex", "https://fruitsdex.com/fruits/pomegranate"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/pomegranate"),
        ("FruitLore", "https://fruitlore.com/fruits/pomegranate/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/pomegranate"),
        ("FruitsInfo", "https://www.fruitsinfo.com/Pomegranate-Exotic-fruits.php"),
        ("FoodPrint", "https://foodprint.org/real-food/pomegranates/"),
        ("Freshie Fruit", "https://freshiefruit.com/varieties/pomegranate/"),
        ("Have A Plant", "https://fruitsandveggies.org/fruits-and-veggies-101/pomegranate/"),
        ("FruitGuides", "https://fruitguides.com/exotic/pomegranate"),
    ],
    "Pink coconut": [
        ("FruitsDex", "https://fruitsdex.com/fruits/coconut"),
        ("TaamiBerry", "https://www.taamiberry.com/fruit/coconut"),
        ("FruitLore", "https://fruitlore.com/fruits/coconut/"),
        ("Frutopedia", "https://frutopedia.com/en/fruit/coconut"),
        ("FoodPrint", "https://foodprint.org/real-food/coconut/"),
        ("Have A Plant", "https://fruitsandveggies.org/fruits-and-veggies-101/coconut/"),
    ],
}

HAVE_A_PLANT = {
    "Guava": {
        "howToSelect": "Select guavas that give to gentle pressure and are unblemished.",
        "howToRipen": "Ripen guavas at room temperature until they give to gentle pressure.",
        "howToStore": "Refrigerate ripe guavas immediately and use within 4 days.",
    },
    "Papaya": {
        "howToSelect": "Select papayas that are firm with some yellow streaks and free of blemishes.",
        "howToStore": "Keep papayas at room temperature for 2–3 days until they are totally yellow to orange.",
    },
    "Strawberry": {
        "howToSelect": "Choose shiny, firm strawberries with a bright red color. Caps should be fresh, green, and intact. Avoid shriveled, mushy, or leaky berries.",
        "howToStore": "Do not wash strawberries until ready to eat. Store in the refrigerator for 1–3 days.",
        "washingInstructions": "Do not wash strawberries until ready to eat.",
    },
    "Pink coconut": {
        "howToSelect": "Choose coconuts that are heavy for their size and without soft or moldy spots on the eyes. Liquid should be heard when the nut is shaken.",
        "howToStore": "Store unopened coconuts at room temperature for up to two months. Once opened, refrigerate in a plastic bag for up to one week.",
    },
}


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def is_generic(value) -> bool:
    if isinstance(value, list):
        return not value or value == ["Fresh fruit"]
    if isinstance(value, dict):
        return not value
    return value in GENERIC


def fill(target: dict, key: str, value) -> None:
    if value in (None, "", []):
        return
    if is_generic(target.get(key)):
        target[key] = value


def clean_text(value: str | None) -> str | None:
    if not value:
        return None
    value = re.sub(r"\s+", " ", value).strip()
    value = re.sub(r"\s*Sensory & practical profile$", "", value).strip()
    value = re.sub(r"\s*Interactive map centered on the region of origin\.?$", "", value).strip()
    value = re.sub(r"\s*Nutritional Values per 100g of .+$", "", value).strip()
    value = re.sub(r"\s*What are the varieties of .+$", "", value).strip()
    return value or None


def clean_how_to_eat(value: str | None) -> str | None:
    if not value:
        return None
    matches = re.findall(
        r"How to eat ([A-Z0-9“\"].+?)(?:\.|Typical price|$)",
        value,
    )
    cleaned = []
    for match in matches:
        text = clean_text(match)
        if not text:
            continue
        if text.lower().startswith(("compare", "longan", "cempedak", "durian")):
            continue
        if "Compare Finder" in text or "Taste fingerprint" in text:
            continue
        cleaned.append(text if text.endswith(".") else text + ".")
    if cleaned:
        return cleaned[-1]
    if value.startswith("Compare"):
        return None
    return clean_text(value)


def split_list(value: str | None) -> list[str] | None:
    value = clean_text(value)
    if not value:
        return None
    if value.lower().startswith("no widely recognized"):
        return None
    value = re.sub(r"^(Varieties|Main types|Cultivars developed by research institutes):\s*", "", value)
    parts = []
    current = []
    depth = 0
    for char in value:
        if char == "(":
            depth += 1
        elif char == ")" and depth:
            depth -= 1
        if char == "," and depth == 0:
            part = "".join(current).strip(" .")
            if part:
                parts.append(part)
            current = []
            continue
        current.append(char)
    tail = "".join(current).strip(" .")
    if tail:
        parts.append(tail)
    return parts or None


def useful_fact(value: str | None) -> str | None:
    value = clean_text(value)
    if not value:
        return None
    blocked = (
        "medicine",
        "medical",
        "sedative",
        "cancer",
        "blood pressure",
        "cure",
        "treat",
        "tonic",
        "aphrodisiac",
    )
    sentences = [part.strip() for part in re.split(r"(?<=[.!])\s+", value) if part.strip()]
    kept = [sentence for sentence in sentences if not any(word in sentence.lower() for word in blocked)]
    return " ".join(kept) or None


def variety_record(fruit: dict, name: str, index: int) -> dict:
    basic = fruit["basicInformation"]
    physical = fruit["physicalCharacteristics"]
    return {
        "varietyId": f"VAR-{basic['fruitId']}-{index:02d}",
        "varietyName": name,
        "varietyImage": basic["mainImage"],
        "scientificName": basic["fruitSpecies"],
        "origin": basic.get("origin"),
        "skinColor": physical.get("skinColor"),
        "fleshColor": physical.get("fleshColor"),
        "taste": physical.get("taste"),
        "texture": physical.get("texture"),
        "averageWeight": physical.get("averageWeight"),
        "size": physical.get("size"),
        "seedCharacteristics": physical.get("seedType"),
        "season": basic.get("season"),
        "growingRegions": fruit["geographicInformation"].get("growingRegions"),
        "specialCharacteristics": None,
        "description": f"Named cultivar or type recorded from public fruit reference pages: {name}.",
    }


def apply_kew(record: dict) -> None:
    name = record["basicInformation"]["fruitName"]
    url, native = KEW[name]
    record["basicInformation"]["kewUrl"] = url
    record["basicInformation"]["nativeRegion"] = native
    record["basicInformation"]["origin"] = native
    record["geographicInformation"]["countryOfOrigin"] = native
    record["geographicInformation"]["growingRegions"] = native


def apply_fruitlore(record: dict, lore: dict) -> None:
    basic = record["basicInformation"]
    physical = record["physicalCharacteristics"]
    storage = record["storageAndConsumption"]
    growing = record["growingAndCultivation"]
    geo = record["geographicInformation"]
    culinary = record["culinaryUses"]

    season = clean_text(lore.get("peakSeason"))
    fill(basic, "season", season)
    fill(basic, "availability", f"Peak season listed as {season}." if season else None)
    fill(growing, "growingSeason", season)
    fill(growing, "harvestingSeason", season)
    fill(geo, "harvestCalendar", season)
    fill(geo, "seasonalAvailabilityByCountry", season)

    grown = split_list(lore.get("grownIn"))
    if grown:
        fill(geo, "growingCountries", grown)
        fill(growing, "majorProducingCountries", grown)

    ripe = clean_text(lore.get("ripeWhen"))
    picking = clean_text(lore.get("picking"))
    storing = clean_text(lore.get("storing"))
    how = clean_how_to_eat(lore.get("howToEat"))
    fill(physical, "ripenessIndicators", ripe)
    fill(storage, "howToIdentifyRipeFruit", ripe)
    fill(storage, "howToSelect", picking)
    fill(storage, "howToStore", storing)
    fill(physical, "shelfLife", storing)
    fill(storage, "shelfLife", storing)
    if how:
        fill(storage, "cuttingInstructions", how)
        fill(storage, "peelingInstructions", how)

    varieties = split_list(lore.get("varieties"))
    current = record.get("fruitVarieties") or []
    generic_variety = (
        len(current) == 1
        and is_generic(current[0].get("description"))
    )
    if varieties and generic_variety:
        record["fruitVarieties"] = [variety_record(record, name, index) for index, name in enumerate(varieties, start=1)]


def apply_frutopedia(record: dict, fruto: dict) -> None:
    history = record["historyAndInterestingFacts"]
    fill(history, "history", clean_text(fruto.get("history")))
    facts = useful_fact(fruto.get("funFacts"))
    if facts:
        existing = history.get("funFacts") or []
        if facts not in existing:
            history["funFacts"] = existing + [facts]
    description = clean_text(fruto.get("description"))
    if description and is_generic(record["physicalCharacteristics"].get("shape")):
        fill(record["basicInformation"], "fullDescription", description)
    varieties = split_list(fruto.get("varieties"))
    current = record.get("fruitVarieties") or []
    generic_variety = len(current) == 1 and is_generic(current[0].get("description"))
    if varieties and generic_variety:
        record["fruitVarieties"] = [variety_record(record, name, index) for index, name in enumerate(varieties, start=1)]


def apply_fruitsdex(record: dict, fdx: dict) -> None:
    origin_text = clean_text(fdx.get("originText"))
    culinary = clean_text(fdx.get("culinary"))
    if origin_text:
        origin_text = re.sub(r"\s*(World Production|Notable facts)$", "", origin_text).strip()
        fill(record["historyAndInterestingFacts"], "history", origin_text)
    if culinary and "Compare Finder" not in culinary:
        culinary = re.sub(r"\s*Plates$", "", culinary).strip()
        fill(record["culinaryUses"], "popularRecipes", [culinary])
        fill(record["storageAndConsumption"], "cookedConsumption", culinary)
    producer = fdx.get("topProducer")
    if producer and producer not in {"—", "-", None} and len(str(producer)) > 3:
        fill(record["geographicInformation"], "producingCountries", [producer])


def apply_have_a_plant(record: dict) -> None:
    notes = HAVE_A_PLANT.get(record["basicInformation"]["fruitName"])
    if not notes:
        return
    for key, value in notes.items():
        fill(record["storageAndConsumption"], key, value)


def apply_pomegranate(record: dict) -> None:
    basic = record["basicInformation"]
    physical = record["physicalCharacteristics"]
    nutrition = record["nutritionalInformation"]
    health = record["healthInformation"]
    growing = record["growingAndCultivation"]
    storage = record["storageAndConsumption"]
    culinary = record["culinaryUses"]
    geo = record["geographicInformation"]
    languages = record["multilingualInformation"]
    history = record["historyAndInterestingFacts"]

    basic["commonNames"] = ["Anar", "Granada", "Seeded red fruit"]
    basic["shortDescription"] = "A leathery fruit packed with juicy arils. Fitshortie places it second on an iron-fruit list."
    basic["fullDescription"] = (
        "Fitshortie places pomegranate second on an iron-fruit list. "
        "FruitsDex describes Punica granatum as a deciduous shrub 1.5–5 m tall, "
        "first domesticated around the Iranian plateau about 5,000 years ago. "
        "Kew maps the native range from northeastern Türkiye to western and northern Pakistan."
    )
    basic["fruitCategory"] = "Subtropical fruit"
    basic["fruitType"] = "Balausta"
    basic["season"] = "Autumn and winter; Middle East often September to December, India often September to February"
    basic["availability"] = "Seasonal fresh fruit, with stored fruit and juice available longer"

    physical.update({
        "shape": "Round to slightly angular, with a persistent crown-like calyx",
        "size": "About the size of a grapefruit or large orange, often 7–12 cm",
        "averageWeight": "About 280 g for a 4-inch fruit in the USDA household measure",
        "skinColor": "Yellow, orange, pink, or red, depending on cultivar",
        "fleshColor": "Clear, pale pink, or dark red arils around the seeds",
        "texture": "Juicy arils with a crunchy seed; leathery rind and bitter white pith",
        "taste": "They place pomegranate second on an iron-fruit list.",
        "aroma": "Mildly floral-fruity when sound; fermented or musty odor means quality loss",
        "seedType": "Many seeds, each covered by a juicy aril",
        "numberOfSeeds": "Hundreds; Have A Plant notes about 600 juicy seeds in an average fruit",
        "seedColor": "White to deep red arils",
        "edibleParts": "Arils, including the juicy seed coat and the seed",
        "peelEdibility": "Rind and white membranes are not eaten",
        "peelThickness": "Thick, leathery rind",
        "ripenessIndicators": "Heavy for size, with taut leathery skin and slightly flattened, angular sides",
        "shelfLife": "Whole fruit keeps about a month in a cool place, or up to 2 months refrigerated",
    })

    nutrition.update(POMEGRANATE_USDA)

    health["mainHealthBenefits"] = (
        "USDA lists fiber, vitamin C, vitamin K, and potassium in raw pomegranate. "
        "This site does not give medical advice."
    )
    health["dietaryFiberBenefits"] = "About 4.0 g fiber per 100 g when the arils are eaten."
    health["hydrationBenefits"] = "Raw arils are about 78 g water per 100 g."
    health["consumptionPrecautions"] = (
        "Wash the rind before cutting. Discard blackened, moldy, or fermented arils. "
        "Juice can stain fabric. Check original sources before relying on a health claim."
    )
    health["recommendedServingSize"] = "About 100 g arils, or one typical piece"

    record["fruitVarieties"] = [
        variety_record(record, "Wonderful", 1),
        variety_record(record, "Mollar de Elche", 2),
        variety_record(record, "Hicaznar", 3),
        variety_record(record, "Parfianka", 4),
    ]
    record["fruitVarieties"][0]["origin"] = "Global commercial standard, widely grown in California"
    record["fruitVarieties"][0]["description"] = "The main supermarket cultivar in many Western markets; sweet-tart balance."
    record["fruitVarieties"][1]["origin"] = "Spain"
    record["fruitVarieties"][1]["description"] = "Spanish cultivar noted for softer seeds."
    record["fruitVarieties"][2]["origin"] = "Turkey"
    record["fruitVarieties"][2]["description"] = "Turkish cultivar, often more tart."
    record["fruitVarieties"][3]["description"] = "Named cultivar listed by FruitLore and FruitsInfo."

    growing.update({
        "plantType": "Deciduous shrub or small tree",
        "plantHeight": "1.5–5 m",
        "climate": "Hot summers and cool winters; heat- and drought-tolerant once established",
        "sunlightRequirements": "Full sun",
        "growingSeason": basic["season"],
        "harvestingSeason": basic["season"],
        "propagationMethod": "Hardwood cuttings for named cultivars; seed is less reliable",
        "majorProducingCountries": ["India", "Iran", "Turkey", "Spain", "United States"],
        "majorProducingStates": ["California"],
    })

    storage.update({
        "howToSelect": "Choose plump fruit that feels heavy for its size, with taut skin and no moldy cracks.",
        "howToIdentifyRipeFruit": "Heavy for size, taut leathery skin, and slightly flattened angular sides. Pomegranates do not ripen after harvest.",
        "howToRipen": "Pomegranates do not ripen after picking. Buy fruit that is already mature.",
        "howToStore": "Whole fruit keeps about a month in a cool dry place, or up to 2 months refrigerated. Seeded arils keep 4–5 days refrigerated and freeze well.",
        "refrigerationRequirements": "Refrigerate whole fruit for longer holding; refrigerate arils promptly.",
        "roomTemperatureStorage": "About 1 month in a cool dry area.",
        "shelfLife": physical["shelfLife"],
        "freezingInstructions": "Freeze arils in a single layer, then pack them. Whole fruit can also be frozen.",
        "washingInstructions": "Wash the rind before cutting.",
        "peelingInstructions": "Score the rind, open the fruit, and separate the arils from the white pith.",
        "cuttingInstructions": "Quarter the fruit underwater and rub the arils free. Arils sink; pith floats.",
        "rawConsumption": "Yes. Eat the arils fresh.",
        "cookedConsumption": "Juice, molasses, sauces, and savory dishes use pomegranate.",
        "dryingMethods": "Dried sour seeds are used as the spice anardana.",
    })

    culinary.update({
        "popularRecipes": ["Fresh arils", "Pomegranate salad", "Fesenjan", "Chiles en nogada"],
        "fruitJuices": ["Fresh pomegranate juice"],
        "smoothies": ["Pomegranate smoothie"],
        "desserts": ["Arils over yogurt"],
        "salads": ["Arils over salad greens"],
        "jamsAndJellies": ["Pomegranate jelly"],
        "traditionalDishes": ["Fesenjan", "Muhammara", "Chiles en nogada"],
        "foodPairings": ["Yogurt", "Walnuts", "Salads", "Rice"],
        "beverageUses": ["Juice", "Grenadine", "Pomegranate molasses drinks"],
    })

    geo.update({
        "nativeCountries": ["Türkiye", "Iran", "Iraq", "Afghanistan", "Pakistan", "Turkmenistan", "Tajikistan"],
        "growingCountries": ["India", "Iran", "Turkey", "Azerbaijan", "Spain", "United States", "Israel"],
        "producingCountries": ["India", "Iran"],
        "growingRegions": "Native range NE Türkiye to W. & N. Pakistan; widely cultivated in warm dry regions",
        "producingStates": ["California"],
        "seasonalAvailabilityByCountry": "Northern Hemisphere often September to January; Southern Hemisphere often March to May",
        "harvestCalendar": basic["season"],
        "localNames": ["Anar", "Anaar", "Granada", "Nar"],
        "regionalNames": ["Anar", "Granada", "Seeded apple"],
    })

    languages.update({
        "hindiName": "अनार",
        "tamilName": "மாதுளை",
        "spanishName": "Granada",
        "frenchName": "Grenade",
        "germanName": "Granatapfel",
        "portugueseName": "Romã",
        "arabicName": "رمان",
    })

    history.update({
        "history": (
            "Kew places the native range from northeastern Türkiye to western and northern Pakistan. "
            "FoodPrint and FruitsDex describe domestication around the Iranian plateau thousands of years ago, "
            "then spread through the Mediterranean, North India, and later the Americas."
        ),
        "etymology": "The English name comes from Latin words meaning seeded apple. Spanish granada gave grenadine its name.",
        "culturalSignificance": "Used as a symbol of abundance in Persian, Greek, Jewish, and Mediterranean traditions. The city of Granada takes the fruit's Spanish name.",
        "funFacts": [
            "They place pomegranate second on an iron-fruit list.",
            "Have A Plant notes that an average pomegranate contains about 600 juicy seeds.",
            "FruitsDex reports 39.2 million tonnes of pomegranate production in 2024, with India as top producer.",
        ],
        "commercialImportance": "FAO figures republished by FruitsDex list 39.2 million tonnes in 2024, with India as the top producer.",
        "economicImportance": "India is widely listed as the largest producer, followed by Iran.",
    })

    record["seoInformation"]["metaDescription"] = basic["shortDescription"]
    record["seoInformation"]["ogDescription"] = basic["shortDescription"]
    record["card"]["aka"] = "Anar, granada"


def attach_sources(record: dict) -> None:
    name = record["basicInformation"]["fruitName"]
    links = [{"name": label, "url": url} for label, url in SOURCE_LINKS.get(name, [])]
    kew_url = record["basicInformation"].get("kewUrl")
    gbif_url = record["basicInformation"].get("gbifUrl")
    official = []
    if gbif_url:
        official.append({"name": "GBIF", "url": gbif_url})
    if kew_url:
        official.append({"name": "Kew POWO", "url": kew_url})
    if record["nutritionalInformation"].get("calories"):
        official.append({"name": "USDA FoodData Central", "url": "https://fdc.nal.usda.gov/"})
    record["dataManagement"]["sourceLinks"] = official + links
    refs = record["healthInformation"].get("researchReferences") or []
    extra = [item["url"] for item in record["dataManagement"]["sourceLinks"]]
    record["healthInformation"]["researchReferences"] = list(dict.fromkeys(refs + extra))
    record["dataManagement"]["dataSource"] = (
        "Fitshortie public posts, plus GBIF, Kew POWO, USDA FoodData Central, "
        "and the competitor fruit pages listed in readme.md"
    )
    record["dataManagement"]["updatedAt"] = NOW
    record["dataManagement"]["lastVerifiedDate"] = "2026-12-21"
    record["basicInformation"]["season"] = record["basicInformation"].get("season")
    if record["geographicInformation"].get("harvestCalendar") in GENERIC:
        record["geographicInformation"]["harvestCalendar"] = record["basicInformation"]["season"]


def combine_record(record: dict, fruitlore: dict, competitor: dict) -> dict:
    name = record["basicInformation"]["fruitName"]
    apply_kew(record)
    lore = fruitlore.get(name)
    if name == "Giant granadilla":
        lore = competitor.get("fruitloreGiantGranadilla") or lore
    if lore and name != "Wild banana":
        apply_fruitlore(record, lore)
    fruto = (competitor.get("frutopedia") or {}).get(name)
    if fruto:
        apply_frutopedia(record, fruto)
    fdx = (competitor.get("fruitsdex") or {}).get(name)
    if fdx:
        apply_fruitsdex(record, fdx)
    apply_have_a_plant(record)
    if name == "Pomegranate":
        apply_pomegranate(record)
    if name == "Wild banana":
        record["basicInformation"]["fullDescription"] = (
            record["basicInformation"]["fullDescription"]
            + " Competitor banana pages describe commercial seedless bananas, so those pages were not copied onto this seeded wild banana record."
        )
    attach_sources(record)
    return record


def main() -> None:
    fruits = load_jsonl(FRUITS_JSONL)
    fruitlore = json.loads(FRUITLORE.read_text(encoding="utf-8")) if FRUITLORE.exists() else {}
    competitor = json.loads(COMPETITOR.read_text(encoding="utf-8")) if COMPETITOR.exists() else {}
    combined = [combine_record(record, fruitlore, competitor) for record in fruits]
    write_jsonl(FRUITS_JSONL, combined)
    print(f"Combined competitor facts into {len(combined)} fruit records")


if __name__ == "__main__":
    main()
