#!/usr/bin/env python3
"""Convert the fruit dataset to JSONL and add verified research fields."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FRUITS_JSONL = DATA / "fruits.jsonl"
SOURCES_JSONL = DATA / "sources.jsonl"
MEDIA_JSONL = DATA / "media.jsonl"

GBIF = {
    "Durian": ("3152230", "Durio zibethinus Murray", "Malvaceae"),
    "Mangosteen": ("3189571", "Garcinia mangostana L.", "Clusiaceae"),
    "Sapodilla": ("2885158", "Manilkara zapota (L.) P.Royen", "Sapotaceae"),
    "Longan": ("3190008", "Dimocarpus longan Lour.", "Sapindaceae"),
    "Cempedak": ("2984566", "Artocarpus integer (Thunb.) Merr.", "Moraceae"),
    "Screwpine": ("8023236", "Pandanus tectorius Parkinson ex Du Roi", "Pandanaceae"),
    "Palmyra palm fruit": ("2733934", "Borassus flabellifer L.", "Arecaceae"),
    "Snake fruit": ("2731764", "Salacca zalacca (Gaertn.) Voss", "Arecaceae"),
    "Dragon fruit": ("10334868", "Selenicereus undatus (Haw.) D.R.Hunt", "Cactaceae"),
    "Soursop": ("5407273", "Annona muricata L.", "Annonaceae"),
    "Tamarillo": ("2930216", "Solanum betaceum Cav.", "Solanaceae"),
    "Giant granadilla": ("2874183", "Passiflora quadrangularis L.", "Passifloraceae"),
    "Gac fruit": ("2874580", "Momordica cochinchinensis (Lour.) Spreng.", "Cucurbitaceae"),
    "Jackfruit": ("2984565", "Artocarpus heterophyllus Lam.", "Moraceae"),
    "Egg fruit": ("2884309", "Pouteria campechiana (Kunth) Baehni", "Sapotaceae"),
    "Cupuaçu": ("3152208", "Theobroma grandiflorum (Willd. ex Spreng.) Schum.", "Malvaceae"),
    "Star apple": ("2885828", "Chrysophyllum cainito L.", "Sapotaceae"),
    "Custard apple": ("5407099", "Annona squamosa L.", "Annonaceae"),
    "Rambutan": ("5421126", "Nephelium lappaceum L.", "Sapindaceae"),
    "Guava": ("5420380", "Psidium guajava L.", "Myrtaceae"),
    "Papaya": ("2874484", "Carica papaya L.", "Caricaceae"),
    "Kwai muk": ("3764756", "Artocarpus hypargyreus Hance ex Benth.", "Moraceae"),
    "Wild banana": ("2762680", "Musa acuminata Colla", "Musaceae"),
    "Strawberry": ("3029912", "Fragaria × ananassa (Weston) Rozier", "Rosaceae"),
    "Pomegranate": ("5420901", "Punica granatum L.", "Lythraceae"),
    "Pink coconut": ("2735117", "Cocos nucifera L.", "Arecaceae"),
}

KEW = {
    "Durian": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:559531-1", "nativeRegion": "Sumatera to Borneo", "origin": "Sumatera to Borneo"},
    "Mangosteen": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:428073-1", "nativeRegion": "Peninsula Malaysia and Borneo", "origin": "Peninsula Malaysia and Borneo"},
    "Sapodilla": {"url": "https://powo.science.kew.org/taxon/152641-2", "nativeRegion": "Mexico to Colombia", "origin": "Mexico to Colombia"},
    "Longan": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:782795-1", "nativeRegion": "Indian Subcontinent to S. China and NW. Peninsula Malaysia", "origin": "Indian Subcontinent to S. China and NW. Peninsula Malaysia"},
    "Cempedak": {"url": "https://powo.science.kew.org/taxon/582622-1", "nativeRegion": "Peninsula Thailand to Malesia", "origin": "Peninsula Thailand to Malesia"},
    "Screwpine": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:895770-1", "nativeRegion": "Philippines to Pacific", "origin": "Philippines to Pacific"},
    "Palmyra palm fruit": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:664873-1", "nativeRegion": "India to Indo-China, Jawa to Lesser Sunda Islands", "origin": "India to Indo-China, Jawa to Lesser Sunda Islands"},
    "Snake fruit": {"url": "https://powo.science.kew.org/taxon/670335-1", "nativeRegion": "S. Sumatera to SW. Jawa", "origin": "S. Sumatera to SW. Jawa"},
    "Dragon fruit": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:77163184-1", "nativeRegion": "Mexico to Honduras", "origin": "Mexico to Honduras"},
    "Soursop": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:14308-2", "nativeRegion": "S. Mexico to Venezuela and Peru", "origin": "S. Mexico to Venezuela and Peru"},
    "Tamarillo": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:306169-2", "nativeRegion": "S. Tropical America", "origin": "S. Tropical America"},
    "Giant granadilla": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:675390-1", "nativeRegion": "Colombia to Brazil", "origin": "Colombia to Brazil"},
    "Gac fruit": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:293419-1", "nativeRegion": "Tropical & Subtropical Asia to N. Queensland", "origin": "Tropical & Subtropical Asia to N. Queensland"},
    "Jackfruit": {"url": "https://powo.science.kew.org/taxon/850389-1", "nativeRegion": "SW. India", "origin": "SW. India"},
    "Egg fruit": {"url": "https://powo.science.kew.org/taxon/787237-1", "nativeRegion": "Mexico to Central America", "origin": "Mexico to Central America"},
    "Cupuaçu": {"url": "https://powo.science.kew.org/taxon/825580-1", "nativeRegion": "S. Venezuela to N. Bolivia", "origin": "S. Venezuela to N. Bolivia"},
    "Star apple": {"url": "https://powo.science.kew.org/taxon/304384-2", "nativeRegion": "Panama", "origin": "Panama"},
    "Custard apple": {"url": "https://powo.science.kew.org/taxon/72319-1", "nativeRegion": "Mexico to Colombia", "origin": "Mexico to Colombia"},
    "Rambutan": {"url": "https://powo.science.kew.org/taxon/783833-1", "nativeRegion": "S. China to Malesia", "origin": "S. China to Malesia"},
    "Guava": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:600841-1", "nativeRegion": "Peru", "origin": "Peru"},
    "Papaya": {"url": "https://powo.science.kew.org/taxon/30011248-2", "nativeRegion": "S. Mexico to Venezuela", "origin": "S. Mexico to Venezuela"},
    "Kwai muk": {"url": "https://powo.science.kew.org/taxon/850393-1", "nativeRegion": "S. China to Hainan", "origin": "S. China to Hainan"},
    "Wild banana": {"url": "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:77514256-1", "nativeRegion": "Tropical & Subtropical Asia", "origin": "Tropical & Subtropical Asia"},
    "Strawberry": {"url": "https://powo.science.kew.org/taxon/30117681-2", "nativeRegion": "Garden hybrid of Fragaria chiloensis and Fragaria virginiana", "origin": "Garden hybrid of Fragaria chiloensis and Fragaria virginiana"},
    "Pomegranate": {"url": "https://powo.science.kew.org/taxon/554129-1", "nativeRegion": "NE. Türkiye to W. & N. Pakistan", "origin": "NE. Türkiye to W. & N. Pakistan"},
    "Pink coconut": {"url": "https://powo.science.kew.org/taxon/666160-1", "nativeRegion": "Central Malesia to SW. Pacific", "origin": "Central Malesia to SW. Pacific"},
}

USDA = {
    "Durian": {
        "source": "USDA FoodData Central SR Legacy, FDC 168192, Durian, raw or frozen, per 100 g",
        "calories": "147 kcal",
        "energy": "615 kJ",
        "carbohydrates": "27.1 g",
        "dietaryFiber": "3.8 g",
        "protein": "1.5 g",
        "totalFat": "5.3 g",
        "transFat": "0 g",
        "cholesterol": "0 mg",
        "waterContent": "65.0 g",
        "vitaminA": "2 µg RAE",
        "vitaminB1": "0.374 mg",
        "vitaminB2": "0.200 mg",
        "vitaminB3": "1.074 mg",
        "vitaminB5": "0.230 mg",
        "vitaminB6": "0.316 mg",
        "vitaminB9": "36 µg",
        "vitaminB12": "0 µg",
        "vitaminC": "19.7 mg",
        "calcium": "6 mg",
        "iron": "0.43 mg",
        "magnesium": "30 mg",
        "phosphorus": "39 mg",
        "potassium": "436 mg",
        "sodium": "2 mg",
        "zinc": "0.28 mg",
        "copper": "0.207 mg",
        "manganese": "0.325 mg",
        "carotenoids": "Beta-carotene 23 µg",
    },
    "Sapodilla": {
        "source": "USDA FoodData Central SR Legacy, FDC 167759, Sapodilla, raw, per 100 g",
        "calories": "83 kcal",
        "energy": "347 kJ",
        "carbohydrates": "20.0 g",
        "dietaryFiber": "5.3 g",
        "protein": "0.4 g",
        "totalFat": "1.1 g",
        "saturatedFat": "0.194 g",
        "waterContent": "78.0 g",
        "vitaminA": "3 µg RAE",
        "vitaminB1": "0 mg",
        "vitaminB2": "0.020 mg",
        "vitaminB3": "0.200 mg",
        "vitaminB6": "0.037 mg",
        "vitaminB9": "14 µg",
        "vitaminB12": "0 µg",
        "vitaminC": "14.7 mg",
        "calcium": "21 mg",
        "iron": "0.80 mg",
        "magnesium": "12 mg",
        "phosphorus": "12 mg",
        "potassium": "193 mg",
        "sodium": "12 mg",
        "zinc": "0.10 mg",
    },
    "Jackfruit": {
        "source": "USDA FoodData Central SR Legacy, FDC 174687, Jackfruit, raw, per 100 g",
        "calories": "95 kcal",
        "energy": "397 kJ",
        "carbohydrates": "23.2 g",
        "naturalSugars": "19.1 g",
        "dietaryFiber": "1.5 g",
        "protein": "1.7 g",
        "totalFat": "0.64 g",
        "cholesterol": "0 mg",
        "waterContent": "73.5 g",
        "vitaminA": "5 µg RAE",
        "vitaminB1": "0.10 mg",
        "vitaminB2": "0.06 mg",
        "vitaminB3": "0.92 mg",
        "vitaminB6": "0.33 mg",
        "vitaminB9": "24 µg",
        "vitaminB12": "0 µg",
        "vitaminC": "13.7 mg",
        "vitaminE": "0.34 mg",
        "calcium": "24 mg",
        "iron": "0.23 mg",
        "magnesium": "29 mg",
        "phosphorus": "21 mg",
        "potassium": "448 mg",
        "sodium": "2 mg",
        "zinc": "0.13 mg",
        "copper": "0.08 mg",
        "manganese": "0.04 mg",
    },
    "Guava": {
        "source": "USDA FoodData Central, Guavas, common, raw, per 100 g",
        "calories": "68 kcal",
        "carbohydrates": "14.3 g",
        "dietaryFiber": "5.4 g",
        "protein": "2.6 g",
        "totalFat": "1.0 g",
        "vitaminA": "31 µg RAE",
        "vitaminC": "228 mg",
        "potassium": "417 mg",
        "sodium": "2 mg",
    },
    "Papaya": {
        "source": "USDA FoodData Central, Papayas, raw, per 100 g",
        "calories": "43 kcal",
        "carbohydrates": "10.8 g",
        "dietaryFiber": "1.7 g",
        "protein": "0.5 g",
        "totalFat": "0.3 g",
        "vitaminA": "47 µg RAE",
        "vitaminC": "60.9 mg",
        "potassium": "182 mg",
        "sodium": "8 mg",
    },
    "Longan": {
        "source": "USDA FoodData Central SR Legacy, FDC 169089, Longans, raw, per 100 g",
        "calories": "60 kcal",
        "carbohydrates": "15.1 g",
        "dietaryFiber": "1.1 g",
        "protein": "1.3 g",
        "totalFat": "0.1 g",
        "vitaminC": "84 mg",
        "potassium": "266 mg",
        "sodium": "0 mg",
    },
    "Soursop": {
        "source": "USDA FoodData Central SR Legacy, FDC 167761, Soursop, raw, per 100 g",
        "calories": "66 kcal",
        "carbohydrates": "16.8 g",
        "dietaryFiber": "3.3 g",
        "protein": "1.0 g",
        "totalFat": "0.3 g",
        "waterContent": "81.2 g",
        "vitaminC": "20.6 mg",
        "potassium": "278 mg",
        "sodium": "14 mg",
    },
    "Strawberry": {
        "source": "USDA FoodData Central SR Legacy, FDC 167762, Strawberries, raw, per 100 g",
        "calories": "32 kcal",
        "carbohydrates": "7.7 g",
        "dietaryFiber": "2.0 g",
        "protein": "0.7 g",
        "totalFat": "0.3 g",
        "vitaminC": "58.8 mg",
        "potassium": "153 mg",
        "sodium": "1 mg",
    },
    "Pomegranate": {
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
    },
    "Dragon fruit": {
        "source": "USDA FoodData Central FNDDS, FDC 2709234, Dragon fruit, per 100 g",
        "calories": "68 kcal",
        "carbohydrates": "16.2 g",
        "naturalSugars": "12 g",
        "dietaryFiber": "1.8 g",
        "protein": "0.7 g",
        "totalFat": "0.21 g",
        "waterContent": "82.4 g",
        "vitaminC": "19.8 mg",
        "potassium": "206 mg",
        "sodium": "1 mg",
        "calcium": "13 mg",
        "iron": "0.12 mg",
        "magnesium": "14 mg",
        "phosphorus": "18 mg",
    },
}

SOURCES = [
    {"id": "SRC-YT-FIT", "type": "youtube", "name": "Fitshortie", "url": "https://www.youtube.com/channel/UC7vTq7aY0zIbr8a2Fa0a_Zw", "role": "Tasting notes, videos, and Shorts"},
    {"id": "SRC-IG-FIT", "type": "instagram", "name": "Fitshortie", "url": "https://www.instagram.com/fitshortie/?hl=en", "role": "Public fruit captions and reels"},
    {"id": "SRC-IG-MIA", "type": "instagram", "name": "Miami Fruit", "url": "https://www.instagram.com/miamifruit/?hl=en", "role": "Rare tropical fruit growing and tasting posts from South Florida"},
    {"id": "SRC-IG-FH", "type": "instagram", "name": "Fruit Hunters Co", "url": "https://www.instagram.com/fruithuntersco/?hl=en", "role": "Rare tropical fruit harvest posts and ripening notes"},
    {"id": "SRC-FDX", "type": "encyclopedia", "name": "FruitsDex", "url": "https://fruitsdex.com/", "role": "Botanical encyclopedia with sourced nutrition and taxonomy"},
    {"id": "SRC-TAMI", "type": "encyclopedia", "name": "TaamiBerry", "url": "https://www.taamiberry.com/", "role": "Practical fruit encyclopedia with comparison and nutrition tools"},
    {"id": "SRC-FINFO", "type": "encyclopedia", "name": "FruitsInfo", "url": "https://fruitsinfo.com/", "role": "Tropical and exotic fruit information"},
    {"id": "SRC-LORE", "type": "encyclopedia", "name": "FruitLore", "url": "https://fruitlore.com/", "role": "Season, ripeness, and nutrition encyclopedia"},
    {"id": "SRC-PRINT", "type": "encyclopedia", "name": "FoodPrint", "url": "https://foodprint.org/eating-sustainably/real-food-encyclopedia/fruits/", "role": "Fruit encyclopedia with growing and food-system notes"},
    {"id": "SRC-FRUTO", "type": "encyclopedia", "name": "Frutopedia", "url": "https://frutopedia.com/en/", "role": "A-Z fruit catalog with nutrients"},
    {"id": "SRC-GUIDE", "type": "encyclopedia", "name": "FruitGuides", "url": "https://fruitguides.com/", "role": "Fruit directory with season and region notes"},
    {"id": "SRC-FRESH", "type": "encyclopedia", "name": "Freshie Fruit", "url": "https://freshiefruit.com/", "role": "Fruit encyclopedia organized by variety, origin, pairing, and season"},
    {"id": "SRC-PLANT", "type": "guide", "name": "Have A Plant", "url": "https://fruitsandveggies.org/", "role": "How to select, store, and serve produce"},
    {"id": "SRC-FNCD", "type": "cultivar", "name": "Fruit and Nut Cultivars Database", "url": "https://www.fruitandnutlist.org/", "role": "Cultivar names, origins, and descriptions"},
    {"id": "SRC-PIPPIN", "type": "cultivar", "name": "Orange Pippin", "url": "https://www.orangepippin.com/", "role": "Apple, pear, plum, and cherry variety notes"},
    {"id": "SRC-RFCI", "type": "rare-fruit", "name": "Rare Fruit Council International", "url": "https://www.rarefruit.org/", "role": "Rare and tropical fruit growing community"},
    {"id": "SRC-GBIF", "type": "taxonomy", "name": "GBIF", "url": "https://www.gbif.org/", "role": "Accepted scientific names and taxonomy"},
    {"id": "SRC-KEW", "type": "taxonomy", "name": "Plants of the World Online", "url": "https://powo.science.kew.org/", "role": "Accepted names, family, and native range"},
    {"id": "SRC-USDA", "type": "nutrition", "name": "USDA FoodData Central", "url": "https://fdc.nal.usda.gov/", "role": "Public nutrition tables per 100 g"},
    {"id": "SRC-FAO", "type": "agriculture", "name": "FAO", "url": "https://www.fao.org/", "role": "Food, agriculture, and production context"},
    {"id": "SRC-NIN", "type": "nutrition", "name": "ICMR-NIN", "url": "https://www.nin.res.in/", "role": "Indian nutrition research and IFCT 2017"},
]

MEDIA = [
    {"type": "video", "id": "NNC_-zT7o4o", "title": "This Fruit Is Worth the Hype", "note": "Screwpine, palmyra palm, and the top 5 sweetest fruits."},
    {"type": "video", "id": "tfkV9Jnnr7Y", "title": "This Fruit Has the Brightest Colors", "note": "Seeded banana, screwpine, longan, and sapodilla."},
    {"type": "video", "id": "OyodveSGuIw", "title": "Top 10 Fruits That Changed Everything For Me", "note": "Durian, guava, dragon fruit, gac, snake fruit, and more."},
    {"type": "video", "id": "mnqeA7IXnlQ", "title": "This Fruit Is More Beautiful Inside", "note": "A recent Fitshortie tasting video."},
    {"type": "video", "id": "faxvDVh33Fw", "title": "3 Fruits That Taste Better Than They Look", "note": "Short tasting video from the channel."},
    {"type": "video", "id": "Pogd8nP018U", "title": "Top 10 Fruits That Are Impossible To Forget", "note": "A recent top-10 fruit countdown."},
    {"type": "video", "id": "FgAOGiiOIeM", "title": "This Fruit Is Nature's Candy", "note": "Top 3 exotic fruits."},
    {"type": "video", "id": "cfGxoQSDwnY", "title": "This Fruit Is a True Tropical Gem", "note": "A tropical fruit the channel says is worth adding to a list."},
    {"type": "video", "id": "Yhk2WE48eLg", "title": "The Most Incredible Fruits Worth Trying", "note": "A recent long-form fruit roundup."},
    {"type": "short", "id": "sd0NwfTaFDQ", "title": "The Most Amazing Fruit In The World", "note": "Screwpine / pandanus opening and taste."},
    {"type": "short", "id": "3j6ReTxMeac", "title": "Brown Sugar Fruit", "note": "Sapodilla, also called chico."},
    {"type": "short", "id": "LxUgALEJuiI", "title": "Top 5 Sweetest Fruits", "note": "Sapodilla, longan, egg fruit, durian, cempedak."},
    {"type": "short", "id": "Ngar-dF014s", "title": "This fruit tastes like alcohol!", "note": "Kwai muk, sour like cherry liquor."},
    {"type": "instagram", "title": "Top 5 Fruits In Bali", "caption": "5. Mangosteen, 4. Dragon fruit, 3. Utu, 2. Wani white mango, 1. Durian.", "image": "https://upload.wikimedia.org/wikipedia/commons/b/bc/Durian_in_black.jpg", "url": "https://www.instagram.com/fitshortie/reel/CtbXyawBAaX/", "account": "fitshortie"},
    {"type": "instagram", "title": "Top 5 Fruits", "caption": "Tamarillo tastes like pizza sauce, soursop is sweet, sour and creamy, granadilla is sweet and floral, mangosteen is the queen, snake fruit has garlic texture with apple flavor.", "image": "https://upload.wikimedia.org/wikipedia/commons/1/1f/Solanum_betaceum-IMG_0242.jpg", "url": "https://www.instagram.com/fitshortie/reel/C0giO7dBJxv/", "account": "fitshortie"},
    {"type": "instagram", "title": "TOP 9 Fruits in Vietnam", "caption": "Gac fruit, giant passion fruit, nipa palm, screwpine, kadsura, durian, custard apple, star apple, sapodilla.", "image": "https://upload.wikimedia.org/wikipedia/commons/d/d4/Qua_Gac.JPG", "url": "https://www.instagram.com/fitshortie/reel/DHsaRihTL7K/", "account": "fitshortie"},
    {"type": "instagram", "title": "Top 5 weirdest fruits", "caption": "Gac fruit, nipa palm, screwpine, giant granadilla, and kadsura, which they say looks like alien dragon eggs.", "image": "https://upload.wikimedia.org/wikipedia/commons/6/69/Pandanus_utilis_fruit.JPG", "url": "https://www.instagram.com/fitshortie/reel/CttfUM-BvZj/", "account": "fitshortie"},
    {"type": "instagram", "title": "Top 5 Fruits In Costa Rica", "caption": "Biggest soursop, pink bananas, cupuaçu, cassabanana, and safou or butter pear.", "image": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Annona_muricata_1.jpg", "url": "https://www.instagram.com/fitshortie/reel/C0d9hqtB_Jq/", "account": "fitshortie"},
    {"type": "instagram", "title": "Top 3 Fruits High In Iron", "caption": "Strawberries, pomegranate, and red dragon fruit.", "image": "https://upload.wikimedia.org/wikipedia/commons/2/29/PerfectStrawberry.jpg", "url": "https://www.instagram.com/fitshortie/reel/Cr08IYHong1/", "account": "fitshortie"},
    {"type": "instagram", "title": "Know thy Artocarpus", "caption": "Jackfruit, cempedak, cempejack, tarap, and rare mentawak, with tasting notes for each.", "image": "https://upload.wikimedia.org/wikipedia/commons/3/3b/The_jackfruit_is_holding_on_to_the_tree.jpg", "url": "https://www.instagram.com/fitshortie/p/C03CIRChg1y/", "account": "fitshortie"},
    {"type": "instagram", "title": "Brown sugar fruit", "caption": "The sweetest, juiciest fruit ever. A truly ripe one can taste like pure brown sugar.", "image": "https://upload.wikimedia.org/wikipedia/commons/0/00/%E0%B4%B8%E0%B4%AA%E0%B5%8D%E0%B4%AA%E0%B5%8B%E0%B4%9F%E0%B5%8D%E0%B4%9F.jpg", "url": "https://www.instagram.com/fitshortie/reel/CtwLyqLBtG8/", "account": "fitshortie"},
    {"type": "instagram", "title": "Peanut butter fruit", "caption": "Miami Fruit describes peanut butter fruit as tasting like a blend of peanut butter and sweet jelly, grown on their South Florida farm.", "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Peanut_butter_fruit.jpg", "url": "https://www.instagram.com/reel/DBH7hN4SwtX/", "account": "miamifruit"},
    {"type": "instagram", "title": "Banana varieties", "caption": "Miami Fruit notes that hundreds of banana varieties grow in South Florida.", "image": "https://upload.wikimedia.org/wikipedia/commons/8/8a/Banana-Single.jpg", "url": "https://www.instagram.com/miamifruit/reel/Cz3oJb1OMB1/", "account": "miamifruit"},
    {"type": "instagram", "title": "Orange Crush jackfruit", "caption": "Fruit Hunters notes that jackfruit is the largest tree-borne fruit and can weigh up to 100 pounds.", "image": "https://upload.wikimedia.org/wikipedia/commons/3/3b/The_jackfruit_is_holding_on_to_the_tree.jpg", "url": "https://www.instagram.com/fruithuntersco/reel/CruF8b1J_-a/?hl=en", "account": "fruithuntersco"},
    {"type": "instagram", "title": "Green star apple", "caption": "Fruit Hunters showed a green star apple variety grafted from the Dominican Republic, San Cristobal area.", "image": "https://upload.wikimedia.org/wikipedia/commons/a/ab/Chrusophyllum_cainito.jpg", "url": "https://www.instagram.com/fruithuntersco/p/CN3dUTDpuqQ/?hl=en", "account": "fruithuntersco"},
]


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def enrich(record: dict) -> dict:
    name = record["basicInformation"]["fruitName"]
    gbif_id, scientific, family = GBIF[name]
    record["basicInformation"]["scientificName"] = scientific
    record["basicInformation"]["fruitFamily"] = family
    record["basicInformation"]["gbifId"] = gbif_id
    record["basicInformation"]["gbifUrl"] = f"https://www.gbif.org/species/{gbif_id}"
    kew = KEW.get(name)
    if kew:
        record["basicInformation"]["kewUrl"] = kew["url"]
        record["basicInformation"]["nativeRegion"] = kew["nativeRegion"]
        record["basicInformation"]["origin"] = kew["origin"]
        record["geographicInformation"]["countryOfOrigin"] = kew["origin"]
    else:
        record["basicInformation"]["kewUrl"] = None
    if name in USDA:
        record["nutritionalInformation"].update(USDA[name])
    elif name == "Rambutan":
        record["nutritionalInformation"]["source"] = "No USDA raw rambutan entry was verified in this research pass"
    refs = record["healthInformation"].get("researchReferences") or []
    extra = [
        record["basicInformation"]["gbifUrl"],
        "https://fdc.nal.usda.gov/",
    ]
    if kew:
        extra.append(kew["url"])
    record["healthInformation"]["researchReferences"] = list(dict.fromkeys(refs + extra))
    record["dataManagement"]["dataSource"] = (
        "Fitshortie public posts, plus GBIF, Kew POWO, USDA FoodData Central, "
        "and the fruit reference sites listed in readme.md"
    )
    record["dataManagement"]["verificationStatus"] = "partially_verified"
    return record


def main() -> None:
    fruits = [enrich(item) for item in load_jsonl(FRUITS_JSONL)]
    write_jsonl(FRUITS_JSONL, fruits)
    write_jsonl(SOURCES_JSONL, SOURCES)
    write_jsonl(MEDIA_JSONL, MEDIA)
    print(f"Wrote {len(fruits)} fruits, {len(SOURCES)} sources, {len(MEDIA)} media rows")


if __name__ == "__main__":
    main()
