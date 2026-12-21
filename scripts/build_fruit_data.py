#!/usr/bin/env python3
"""Build the Fruit Info dataset with the complete field schema."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "fruits.json"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
NA = None


def nutrition(**kwargs):
    fields = [
        "calories", "energy", "carbohydrates", "naturalSugars", "dietaryFiber",
        "protein", "totalFat", "saturatedFat", "monounsaturatedFat",
        "polyunsaturatedFat", "transFat", "cholesterol", "waterContent",
        "vitaminA", "vitaminB1", "vitaminB2", "vitaminB3", "vitaminB5",
        "vitaminB6", "vitaminB7", "vitaminB9", "vitaminB12", "vitaminC",
        "vitaminD", "vitaminE", "vitaminK", "calcium", "iron", "magnesium",
        "phosphorus", "potassium", "sodium", "zinc", "copper", "manganese",
        "selenium", "fluoride", "iodine", "glycemicIndex", "glycemicLoad",
        "antioxidants", "carotenoids", "polyphenols", "organicAcids",
    ]
    data = {key: NA for key in fields}
    data.update(kwargs)
    data["serving"] = "per 100 g edible portion"
    data["source"] = kwargs.get("source", "USDA FoodData Central values as published in public nutrition tables")
    return data


def names(**kwargs):
    fields = [
        "englishName", "hindiName", "gujaratiName", "marathiName", "tamilName",
        "teluguName", "bengaliName", "kannadaName", "malayalamName", "punjabiName",
        "spanishName", "frenchName", "germanName", "arabicName", "chineseName",
        "japaneseName", "portugueseName", "russianName",
    ]
    aliases = {key.replace("Name", ""): key for key in fields}
    data = {key: NA for key in fields}
    for key, value in kwargs.items():
        dest = aliases.get(key, key)
        if dest in data:
            data[dest] = value
    return data


def complete_variety(fruit: dict, variety: dict, index: int) -> dict:
    variety_id = variety.get("varietyId") or variety.get("id") or f"VAR-{fruit['id']}-{index:02d}"
    return {
        "varietyId": variety_id,
        "varietyName": variety.get("varietyName") or variety.get("name") or fruit["name"],
        "varietyImage": variety.get("varietyImage") or fruit["image"],
        "scientificName": variety.get("scientificName") or fruit["scientificName"],
        "origin": variety.get("origin") or fruit.get("origin"),
        "skinColor": variety.get("skinColor") or fruit.get("skinColor"),
        "fleshColor": variety.get("fleshColor") or fruit.get("fleshColor"),
        "taste": variety.get("taste") or fruit.get("taste") or fruit.get("tasteNote"),
        "texture": variety.get("texture") or fruit.get("texture"),
        "averageWeight": variety.get("averageWeight") or fruit.get("averageWeight"),
        "size": variety.get("size") or fruit.get("size"),
        "seedCharacteristics": variety.get("seedCharacteristics") or fruit.get("seedType"),
        "season": variety.get("season") or fruit.get("season"),
        "growingRegions": variety.get("growingRegions") or fruit.get("nativeRegion"),
        "specialCharacteristics": variety.get("specialCharacteristics"),
        "description": variety.get("description") or fruit.get("shortDescription"),
    }


def complete_varieties(fruit: dict) -> list:
    items = fruit.get("varieties") or []
    if not items:
        items = [{
            "id": f"VAR-{fruit['id']}-01",
            "name": fruit["name"],
            "description": "No named cultivar was recorded in the current research pass. This variety record uses the fruit's general characteristics.",
        }]
    return [complete_variety(fruit, item, index) for index, item in enumerate(items, start=1)]


FRUITS = [
    {
        "id": "FRT-001",
        "name": "Durian",
        "scientificName": "Durio zibethinus",
        "commonNames": ["King of fruits", "Durio"],
        "slug": "durian",
        "shortDescription": "A large spiky tropical fruit known for creamy flesh and a strong aroma.",
        "fullDescription": "Fitshortie calls durian fluffy custard, vanilla cream, burnt caramel, and white chocolate. Wikipedia describes it as the edible fruit of trees in the genus Durio, most often Durio zibethinus.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/b/bc/Durian_in_black.jpg",
        "category": "Tropical fruit",
        "family": "Malvaceae",
        "genus": "Durio",
        "species": "Durio zibethinus",
        "fruitType": "Capsule / arillate fruit",
        "origin": "Borneo and Sumatra",
        "nativeRegion": "Southeast Asia",
        "season": "Main season often June to August, with regional variation",
        "availability": "Seasonal in producing countries; frozen pulp exported",
        "shape": "Oval to round, covered in sharp spines",
        "size": "Large, often 1 to 3 kg",
        "averageWeight": "1.5 kg",
        "length": "15-30 cm",
        "width": "15 cm",
        "skinColor": "Green to brown",
        "fleshColor": "Pale yellow to deep gold",
        "texture": "Creamy, custard-like",
        "taste": "Sweet, savory, custard, vanilla, caramel",
        "aroma": "Very strong, sulfurous and fruity",
        "seedType": "Large seeds inside each locule",
        "numberOfSeeds": "Several large seeds",
        "seedColor": "Brown",
        "seedSize": "Large, chestnut-like",
        "edibleParts": "Aril / flesh around the seed",
        "peelEdibility": "Not eaten",
        "peelThickness": "Thick, woody, spiny husk",
        "ripenessIndicators": "Strong aroma, slight husk crack, hollow sound when tapped",
        "shelfLife": "A few days at room temperature once ripe",
        "tags": ["sweet", "bali", "asia"],
        "aka": "King of fruits",
        "tasteNote": "Fitshortie calls durian fluffy custard, vanilla cream, burnt caramel, and white chocolate. One tasting note compared a fruit to white chocolate and butter popcorn.",
        "how": "They open ripe fruit along the natural star or seam, then eat the soft flesh around the seed. Every durian can taste different.",
        "source": "YouTube: This Fruit Is Worth the Hype; Top 10 Fruits That Changed Everything For Me. Instagram: Top 5 Fruits In Bali.",
        "sourceUrl": "https://www.youtube.com/watch?v=NNC_-zT7o4o",
        "nutrition": nutrition(calories="147 kcal", energy="615 kJ", carbohydrates="27.1 g", dietaryFiber="3.8 g", protein="1.5 g", totalFat="5.3 g", vitaminC="19.7 mg", potassium="436 mg", sodium="2 mg"),
        "health": {
            "mainHealthBenefits": "Provides energy, fiber, and potassium. Fitshortie treats it as a prized tasting fruit, not a medical treatment.",
            "digestiveHealthBenefits": "Contains dietary fiber.",
            "hydrationBenefits": "Flesh is moist, but water content is lower than many juicy fruits.",
            "possibleSideEffects": "Strong smell; some people dislike the taste. Eat ripe fruit only.",
            "consumptionPrecautions": "The husk is spiny. Do not eat unripe fruit.",
            "recommendedServingSize": "A few pods, about 100 g",
        },
        "varieties": [
            {"id": "VAR-DUR-01", "name": "Monthong", "origin": "Thailand", "taste": "Sweet, milder aroma", "description": "A widely traded Thai cultivar."},
            {"id": "VAR-DUR-02", "name": "Musang King", "origin": "Malaysia", "taste": "Bittersweet, creamy", "description": "A premium Malaysian cultivar."},
            {"id": "VAR-DUR-03", "name": "Red durian", "origin": "Borneo", "taste": "Fitshortie compared one red durian to avocado with a little sugar", "description": "A wild or local red-fleshed type shown in jungle videos."},
        ],
        "growing": {
            "plantType": "Evergreen tropical tree",
            "climate": "Hot, humid tropics",
            "majorProducingCountries": ["Thailand", "Malaysia", "Indonesia"],
            "propagationMethod": "Seed and grafting",
        },
        "storage": {
            "howToSelect": "Choose fruit with a strong aroma and intact husk.",
            "howToIdentifyRipeFruit": "Aroma is strong and the husk may show a slight split.",
            "howToStore": "Eat soon after ripening; refrigerate pulp briefly.",
            "peelingInstructions": "Open along the natural seams; do not eat the husk.",
            "rawConsumption": "Yes, the ripe arils are eaten raw.",
        },
        "culinary": {
            "popularRecipes": ["Fresh durian", "Durian sticky rice", "Durian ice cream"],
            "desserts": ["Durian ice cream", "Durian cake"],
            "traditionalDishes": ["Tempoyak in parts of Indonesia and Malaysia"],
        },
        "geo": {
            "countryOfOrigin": "Borneo / Sumatra region",
            "nativeCountries": ["Indonesia", "Malaysia"],
            "growingCountries": ["Thailand", "Malaysia", "Indonesia", "Vietnam", "Philippines"],
            "localNames": ["Durian", "Duren", "ทุเรียน"],
        },
        "languages": names(english="Durian", spanish="Durián", french="Durian", german="Durian", chinese="榴莲", japanese="ドリアン", portuguese="Durian", russian="Дуриан", hindi="ड्यूरियन"),
        "history": {
            "history": "Long cultivated and traded in maritime Southeast Asia.",
            "etymology": "From Malay duri, meaning thorn.",
            "culturalSignificance": "Called the king of fruits in Southeast Asia.",
            "funFacts": ["Many hotels and transit systems restrict fresh durian because of the smell."],
            "commercialImportance": "A high-value export fruit in Thailand and Malaysia.",
        },
        "related": ["Cempedak", "Jackfruit", "Mangosteen"],
    },
    {
        "id": "FRT-002",
        "name": "Mangosteen",
        "scientificName": "Garcinia mangostana",
        "commonNames": ["Queen of fruits", "Mangostan"],
        "slug": "mangosteen",
        "shortDescription": "A purple tropical fruit with sweet white segments.",
        "fullDescription": "Fitshortie ranks mangosteen as the queen of fruits and describes it as refreshing. The edible white segments sit inside a thick purple rind.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/3/34/Sweet_mangosteen.jpg",
        "category": "Tropical fruit",
        "family": "Clusiaceae",
        "genus": "Garcinia",
        "species": "Garcinia mangostana",
        "fruitType": "Berry",
        "origin": "Sunda Islands and Malay Peninsula",
        "nativeRegion": "Southeast Asia",
        "season": "Often overlaps with durian season",
        "availability": "Seasonal fresh fruit",
        "shape": "Round",
        "size": "Small to medium, about 4-8 cm",
        "averageWeight": "80-150 g",
        "skinColor": "Deep purple",
        "fleshColor": "White",
        "texture": "Soft, juicy segments",
        "taste": "Sweet-tart, refreshing",
        "aroma": "Mild and floral",
        "seedType": "Optional seeds in some segments",
        "edibleParts": "White arils",
        "peelEdibility": "Rind is not eaten fresh",
        "peelThickness": "Thick rind",
        "ripenessIndicators": "Rind is deep purple and yields slightly",
        "shelfLife": "Several days if the rind is intact",
        "tags": ["bali", "asia"],
        "aka": "Queen of fruits",
        "tasteNote": "On Instagram they rank mangosteen as the queen of fruits and describe it as refreshing.",
        "how": "The edible white segments sit inside a thick purple rind. It often shows up in Bali durian season posts.",
        "source": "Instagram: Top 5 Fruits In Bali; Top 5 Fruits.",
        "sourceUrl": "https://www.instagram.com/fitshortie/reel/CtbXyawBAaX/",
        "nutrition": nutrition(calories="73 kcal", carbohydrates="17.9 g", dietaryFiber="1.8 g", protein="0.4 g", totalFat="0.6 g", vitaminC="2.9 mg", source="USDA FoodData Central mangosteen entry as republished in public nutrition tables"),
        "health": {
            "mainHealthBenefits": "A refreshing fruit with modest vitamin C.",
            "consumptionPrecautions": "The purple rind can stain. Eat the white segments only.",
        },
        "varieties": [{"id": "VAR-MAN-01", "name": "Purple mangosteen", "origin": "Southeast Asia", "taste": "Sweet-tart", "description": "The common commercial mangosteen."}],
        "growing": {"plantType": "Evergreen tropical tree", "climate": "Humid tropics", "majorProducingCountries": ["Thailand", "Indonesia", "Malaysia"]},
        "storage": {"howToSelect": "Choose heavy fruit with a fresh green calyx.", "howToIdentifyRipeFruit": "Deep purple rind, not hard.", "rawConsumption": "Yes"},
        "culinary": {"popularRecipes": ["Fresh mangosteen"], "desserts": ["Mangosteen sorbet"]},
        "geo": {"nativeCountries": ["Indonesia", "Malaysia"], "growingCountries": ["Thailand", "Indonesia", "Malaysia", "Philippines"], "localNames": ["Manggis", "Mangkhut"]},
        "languages": names(english="Mangosteen", spanish="Mangostán", french="Mangoustan", chinese="山竹", japanese="マンゴスチン", hindi="मैंगोस्टीन"),
        "history": {"culturalSignificance": "Called the queen of fruits.", "etymology": "From Malay manggis via mangosteen."},
        "related": ["Durian", "Rambutan", "Longan"],
    },
    {
        "id": "FRT-003",
        "name": "Sapodilla",
        "scientificName": "Manilkara zapota",
        "commonNames": ["Chico", "Chiku", "Naseberry", "Brown sugar fruit"],
        "slug": "sapodilla",
        "shortDescription": "A brown tropical fruit that Fitshortie calls brown sugar fruit.",
        "fullDescription": "They describe sapodilla as grainy, juicy, and so sweet that a ripe fruit can taste like brown sugar.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/0/00/%E0%B4%B8%E0%B4%AA%E0%B5%8D%E0%B4%AA%E0%B5%8B%E0%B4%9F%E0%B5%8D%E0%B4%9F.jpg",
        "category": "Tropical fruit",
        "family": "Sapotaceae",
        "genus": "Manilkara",
        "species": "Manilkara zapota",
        "fruitType": "Berry",
        "origin": "Southern Mexico and Central America",
        "nativeRegion": "Mesoamerica",
        "season": "Varies by region; often year-round in the tropics",
        "availability": "Common in India, Southeast Asia, and Latin America",
        "shape": "Round to oval",
        "size": "5-9 cm",
        "averageWeight": "75-150 g",
        "skinColor": "Brown",
        "fleshColor": "Light brown to orange-brown",
        "texture": "Soft, grainy, juicy",
        "taste": "Very sweet, brown-sugar like",
        "seedType": "Black shiny seeds",
        "edibleParts": "Flesh; some people also eat the thin skin",
        "peelEdibility": "Skin is edible for some people when ripe",
        "ripenessIndicators": "Fruit yields to gentle pressure and smells sweet",
        "tags": ["sweet", "asia"],
        "aka": "Chico, brown sugar fruit",
        "tasteNote": "They call it brown sugar fruit. A ripe one can taste like scooping brown sugar, with a grainy, juicy flesh.",
        "how": "Open the fruit, press out the flesh, and eat around the seeds. They warn that too many can become too sweet.",
        "source": "YouTube Short: Brown Sugar Fruit. Instagram: The sweetest, juiciest fruit ever.",
        "sourceUrl": "https://www.youtube.com/shorts/3j6ReTxMeac",
        "nutrition": nutrition(calories="83 kcal", carbohydrates="20.0 g", dietaryFiber="5.3 g", protein="0.4 g", totalFat="1.1 g", vitaminC="14.7 mg", potassium="193 mg", calcium="21 mg", iron="0.8 mg"),
        "health": {"mainHealthBenefits": "Provides fiber and natural sugars.", "dietaryFiberBenefits": "About 5.3 g fiber per 100 g.", "consumptionPrecautions": "Unripe fruit is latex-rich and astringent."},
        "varieties": [{"id": "VAR-SAP-01", "name": "Kalipatti", "origin": "India", "taste": "Sweet", "description": "A common Indian chiku cultivar."}],
        "growing": {"plantType": "Evergreen tree", "climate": "Tropical and warm subtropical", "majorProducingCountries": ["India", "Mexico", "Philippines"]},
        "storage": {"howToIdentifyRipeFruit": "Soft, fragrant, no green latex taste.", "howToRipen": "Keep at room temperature until soft.", "rawConsumption": "Yes"},
        "culinary": {"popularRecipes": ["Fresh chiku", "Sapodilla milkshake"], "smoothies": ["Sapodilla smoothie"]},
        "geo": {"countryOfOrigin": "Mexico", "growingCountries": ["India", "Mexico", "Indonesia", "Philippines", "Thailand"], "localNames": ["Chiku", "Sawo", "Nispero"]},
        "languages": names(english="Sapodilla", hindi="चीकू", gujarati="ચીકુ", marathi="चिकू", tamil="சப்போட்டா", spanish="Chicozapote", french="Sapotille", chinese="人心果", portuguese="Sapoti"),
        "history": {"etymology": "Sapodilla comes from Nahuatl tzapotl.", "commercialImportance": "Chicle latex was historically used for chewing gum."},
        "related": ["Egg fruit", "Star apple"],
    },
]


# Remaining fruits use the same schema with research notes and verified botanical names.
MORE = [
    ("FRT-004", "Longan", "Dimocarpus longan", "Cat’s eye, dragon’s eye", "longan", "https://upload.wikimedia.org/wikipedia/commons/c/ca/Longan_tree_at_Pine_Island_Nursery.jpg", ["sweet", "asia"], "Sapindaceae", "Dimocarpus", "Southeast Asia", "Sweet with no sourness or bitterness. They compare it to a green grape with extra sugar.", "Peel the thin shell and eat the translucent flesh around the dark seed.", "YouTube: This Fruit Has the Brightest Colors", "https://www.youtube.com/watch?v=tfkV9Jnnr7Y", "60 kcal", "15.1 g", "1.1 g", "1.3 g", "0.1 g", "84 mg"),
    ("FRT-005", "Cempedak", "Artocarpus integer", "Champedak", "cempedak", "https://upload.wikimedia.org/wikipedia/commons/3/3b/The_jackfruit_is_holding_on_to_the_tree.jpg", ["sweet", "asia"], "Moraceae", "Artocarpus", "Southeast Asia", "Their number-one sweetest fruit. The pods drip a thick, dark-orange caramel syrup.", "Rip the pods from the coat and eat the flesh.", "Instagram: Know thy Artocarpus", "https://www.instagram.com/fitshortie/p/C03CIRChg1y/", NA, NA, NA, NA, NA, NA),
    ("FRT-006", "Screwpine", "Pandanus tectorius", "Pandanus fruit", "screwpine", "https://upload.wikimedia.org/wikipedia/commons/6/69/Pandanus_utilis_fruit.JPG", ["weird", "asia"], "Pandanaceae", "Pandanus", "Old World tropics", "Oily, a little sweet, somewhere between an oily carrot and a mango.", "Wiggle each key until it pops out, then suck the inner end.", "YouTube Short: The Most Amazing Fruit In The World", "https://www.youtube.com/shorts/sd0NwfTaFDQ", NA, NA, NA, NA, NA, NA),
    ("FRT-007", "Palmyra palm fruit", "Borassus flabellifer", "Toddy palm", "palmyra-palm-fruit", "https://upload.wikimedia.org/wikipedia/commons/3/39/Palymyra_in_Tamil_Nadu.jpg", ["weird", "asia"], "Arecaceae", "Borassus", "South and Southeast Asia", "The jelly inside tastes like coconut meat, with a coconut aroma and texture.", "Cut through the tough shell to reach the clear jelly pockets.", "YouTube: This Fruit Is Worth the Hype", "https://www.youtube.com/watch?v=NNC_-zT7o4o", NA, NA, NA, NA, NA, NA),
    ("FRT-008", "Snake fruit", "Salacca zalacca", "Salak", "snake-fruit", "https://upload.wikimedia.org/wikipedia/commons/9/92/Salak_%28Salacca_zalacca%29%2C_2015-05-17.jpg", ["asia", "bali"], "Arecaceae", "Salacca", "Java and Sumatra", "Soft, juicy, and sweet, like green grapes with an alcoholic edge.", "Watch the scaly, spiky skin. It peels a bit like snake skin.", "YouTube: Top 10 Fruits That Changed Everything For Me", "https://www.youtube.com/watch?v=OyodveSGuIw", NA, NA, NA, NA, NA, NA),
    ("FRT-009", "Dragon fruit", "Selenicereus undatus", "Pitaya", "dragon-fruit", "https://upload.wikimedia.org/wikipedia/commons/4/43/Pitaya_cross_section_ed2.jpg", ["bali", "asia", "americas"], "Cactaceae", "Selenicereus", "Southern Mexico and Central America", "Gummy, like a sweet candy, sometimes with lemon-zest sourness.", "Cut and scoop the seeded pulp.", "Instagram: Top 5 Fruits In Bali", "https://www.instagram.com/fitshortie/reel/CtbXyawBAaX/", "60 kcal", "13.0 g", "1.8 g", "1.2 g", "0.4 g", "3 mg"),
    ("FRT-010", "Soursop", "Annona muricata", "Guanabana", "soursop", "https://upload.wikimedia.org/wikipedia/commons/6/6d/Annona_muricata_1.jpg", ["americas"], "Annonaceae", "Annona", "Tropical Americas", "Sweet, sour, and creamy.", "Cut the spiky green fruit and eat the white flesh around the black seeds.", "Instagram: Top 5 Fruits In Costa Rica", "https://www.instagram.com/fitshortie/reel/C0d9hqtB_Jq/", "66 kcal", "16.8 g", "3.3 g", "1.0 g", "0.3 g", "20.6 mg"),
    ("FRT-011", "Tamarillo", "Solanum betaceum", "Tree tomato", "tamarillo", "https://upload.wikimedia.org/wikipedia/commons/1/1f/Solanum_betaceum-IMG_0242.jpg", ["americas"], "Solanaceae", "Solanum", "Andes of South America", "They say it tastes like pizza sauce.", "Cut the egg-shaped fruit and eat the seedy pulp.", "Instagram: Top 5 Fruits", "https://www.instagram.com/fitshortie/reel/C0giO7dBJxv/", "31 kcal", "3.9 g", NA, "1.5 g", "0.4 g", "NA"),
    ("FRT-012", "Giant granadilla", "Passiflora quadrangularis", "Giant passion fruit", "giant-granadilla", "https://upload.wikimedia.org/wikipedia/commons/5/5a/Passiflora_quadrangularis_%28Barbadine_1%29.jpg", ["weird", "asia", "americas"], "Passifloraceae", "Passiflora", "Neotropics", "The biggest passion fruit they show.", "Open the large shell and eat the aromatic pulp and seeds.", "Instagram: Top 5 weirdest fruits", "https://www.instagram.com/fitshortie/reel/CttfUM-BvZj/", NA, NA, NA, NA, NA, NA),
    ("FRT-013", "Gac fruit", "Momordica cochinchinensis", "Gac", "gac-fruit", "https://upload.wikimedia.org/wikipedia/commons/d/d4/Qua_Gac.JPG", ["weird", "asia"], "Cucurbitaceae", "Momordica", "Southeast Asia", "A little like cucumber. They also call it slimy and blood-coloured.", "Eat the flesh around the large seeds.", "Instagram: Top 5 weirdest fruits", "https://www.instagram.com/fitshortie/reel/CttfUM-BvZj/", NA, NA, NA, NA, NA, NA),
    ("FRT-014", "Jackfruit", "Artocarpus heterophyllus", "Nangka, jaca", "jackfruit", "https://upload.wikimedia.org/wikipedia/commons/3/3b/The_jackfruit_is_holding_on_to_the_tree.jpg", ["asia", "bali"], "Moraceae", "Artocarpus", "India", "They treat jackfruit as the familiar cousin of cempedak and note it is the largest tree fruit on record.", "Open the huge fruit and pull the pods.", "Instagram: Know thy Artocarpus", "https://www.instagram.com/fitshortie/p/C03CIRChg1y/", "95 kcal", "23.2 g", "1.5 g", "1.7 g", "0.6 g", "13.7 mg"),
    ("FRT-015", "Egg fruit", "Pouteria campechiana", "Canistel", "egg-fruit", "https://upload.wikimedia.org/wikipedia/commons/c/c8/Egg_fruit_DS.jpg", ["sweet", "americas"], "Sapotaceae", "Pouteria", "Southern Mexico and Central America", "Chalky texture, extremely sweet, like eggnog with too much sugar.", "Eat the yellow flesh when the fruit is fully ripe and soft.", "YouTube: This Fruit Is Worth the Hype", "https://www.youtube.com/watch?v=NNC_-zT7o4o", NA, NA, NA, NA, NA, NA),
    ("FRT-016", "Cupuaçu", "Theobroma grandiflorum", "Cupuassu", "cupuacu", "https://upload.wikimedia.org/wikipedia/commons/3/3c/Cupuassu.jpg", ["americas"], "Malvaceae", "Theobroma", "Amazon basin", "A Costa Rica highlight on their Instagram list, related to cacao.", "Open the hard shell and use the creamy pulp around the seeds.", "Instagram: Top 5 Fruits In Costa Rica", "https://www.instagram.com/fitshortie/reel/C0d9hqtB_Jq/", NA, NA, NA, NA, NA, NA),
    ("FRT-017", "Star apple", "Chrysophyllum cainito", "Caimito", "star-apple", "https://upload.wikimedia.org/wikipedia/commons/a/ab/Chrusophyllum_cainito.jpg", ["asia", "americas"], "Sapotaceae", "Chrysophyllum", "Isthmus of Panama", "Listed among the top Vietnam fruits they wanted people to save and share.", "Cut the round fruit across to show the star pattern.", "Instagram: TOP 9 Fruits in Vietnam", "https://www.instagram.com/fitshortie/reel/DHsaRihTL7K/", "67 kcal", "NA", NA, NA, NA, NA),
    ("FRT-018", "Custard apple", "Annona squamosa", "Sugar apple", "custard-apple", "https://upload.wikimedia.org/wikipedia/commons/4/42/Sugar_apple_on_tree.jpg", ["sweet", "asia", "americas"], "Annonaceae", "Annona", "Tropical Americas", "Named on their Vietnam fruit list with durian, sapodilla, and star apple.", "Break the knobby fruit open and eat the creamy segments.", "Instagram: TOP 9 Fruits in Vietnam", "https://www.instagram.com/fitshortie/reel/DHsaRihTL7K/", "94 kcal", "23.6 g", "4.4 g", "2.1 g", "0.3 g", "36.3 mg"),
    ("FRT-019", "Rambutan", "Nephelium lappaceum", "Hairy fruit", "rambutan", "https://upload.wikimedia.org/wikipedia/commons/8/83/Rambutan_white_background_alt.jpg", ["asia", "bali"], "Sapindaceae", "Nephelium", "Southeast Asia", "A sweet Southeast Asian fruit that appears with mangosteen and durian in tropical market posts.", "Tear the hairy rind and eat the grape-like flesh around the seed.", "Fitshortie tropical fruit posts", "https://www.youtube.com/channel/UC7vTq7aY0zIbr8a2Fa0a_Zw", "82 kcal", "20.9 g", "0.9 g", "0.7 g", "0.2 g", "4.9 mg"),
    ("FRT-020", "Guava", "Psidium guajava", "Guava-pear", "guava", "https://upload.wikimedia.org/wikipedia/commons/8/88/Guava_pink_fruit.jpg", ["asia", "americas"], "Myrtaceae", "Psidium", "Mexico, Central America, northern South America", "They showed unusually large guavas and called guava the fruit highest in protein.", "Cut and eat the seedy flesh.", "YouTube: Top 10 Fruits That Changed Everything For Me", "https://www.youtube.com/watch?v=OyodveSGuIw", "68 kcal", "14.3 g", "5.4 g", "2.6 g", "1.0 g", "228 mg"),
    ("FRT-021", "Papaya", "Carica papaya", "Papaw", "papaya", "https://upload.wikimedia.org/wikipedia/commons/6/6b/Papaya_cross_section_BNC.jpg", ["asia", "americas"], "Caricaceae", "Carica", "Southern Mexico and Central America", "They place papaya on a natural-laxative list and mention papain.", "Cut, scoop the seeds, and eat the orange flesh.", "YouTube: Top 10 Fruits That Changed Everything For Me", "https://www.youtube.com/watch?v=OyodveSGuIw", "43 kcal", "10.8 g", "1.7 g", "0.5 g", "0.3 g", "60.9 mg"),
    ("FRT-022", "Kwai muk", "Artocarpus hypargyreus", "Artocarpus cousin of jackfruit", "kwai-muk", "https://i.ytimg.com/vi/Ngar-dF014s/hqdefault.jpg", ["weird", "asia"], "Moraceae", "Artocarpus", "Southern China", "Super sour, like cherry liquor or a strong shot.", "Eat the flesh carefully; they found some already taken by insects.", "YouTube Short: This fruit tastes like alcohol!", "https://www.youtube.com/shorts/Ngar-dF014s", NA, NA, NA, NA, NA, NA),
    ("FRT-023", "Wild banana", "Musa acuminata", "Seeded banana", "wild-banana", "https://upload.wikimedia.org/wikipedia/commons/8/8a/Banana-Single.jpg", ["asia"], "Musaceae", "Musa", "Southeast Asia", "They say it tastes like a regular banana, but the fruit is full of seeds.", "Eat around the hard seeds. Those seeds can be planted.", "YouTube: This Fruit Has the Brightest Colors", "https://www.youtube.com/watch?v=tfkV9Jnnr7Y", NA, NA, NA, NA, NA, NA),
    ("FRT-024", "Strawberry", "Fragaria × ananassa", "Garden berry", "strawberry", "https://upload.wikimedia.org/wikipedia/commons/2/29/PerfectStrawberry.jpg", ["sweet"], "Rosaceae", "Fragaria", "Europe, hybrid origin", "On Instagram they list strawberries first among fruits high in iron, and note that vitamin C fruit can help iron absorption.", "Eat fresh.", "Instagram: Top 3 Fruits High In Iron", "https://www.instagram.com/fitshortie/reel/Cr08IYHong1/", "32 kcal", "7.7 g", "2.0 g", "0.7 g", "0.3 g", "58.8 mg"),
    ("FRT-025", "Pomegranate", "Punica granatum", "Seeded red fruit", "pomegranate", "https://upload.wikimedia.org/wikipedia/commons/f/fa/Pomegranate_fruit_-_whole_and_piece_with_arils.jpg", ["sweet"], "Lythraceae", "Punica", "Iran and surrounding region", "They place pomegranate second on an iron-fruit list.", "Open and eat the juicy arils.", "Instagram: Top 3 Fruits High In Iron", "https://www.instagram.com/fitshortie/reel/Cr08IYHong1/", "83 kcal", "18.7 g", "4.0 g", "1.7 g", "1.2 g", "10.2 mg"),
    ("FRT-026", "Pink coconut", "Cocos nucifera", "King coconut style pink coconut", "pink-coconut", "https://upload.wikimedia.org/wikipedia/commons/2/26/Coconut.jpg", ["asia", "weird"], "Arecaceae", "Cocos", "Coastal tropics", "Sweet, with a little bitter edge. They say the pink color makes it special.", "Open quickly and drink or eat the flesh.", "YouTube: Top 10 Fruits That Changed Everything For Me", "https://www.youtube.com/watch?v=OyodveSGuIw", "354 kcal", "15.2 g", "9.0 g", "3.3 g", "33.5 g", "3.3 mg"),
]


def expand_more(row):
    (fid, name, sci, aka, slug, image, tags, family, genus, origin, taste, how, source, source_url,
     calories, carbs, fiber, protein, fat, vitc) = row
    nutri = nutrition()
    if calories != NA:
        nutri["calories"] = calories
        nutri["energy"] = calories
    if carbs != NA:
        nutri["carbohydrates"] = carbs
    if fiber != NA:
        nutri["dietaryFiber"] = fiber
    if protein != NA:
        nutri["protein"] = protein
    if fat != NA:
        nutri["totalFat"] = fat
    if vitc != NA:
        nutri["vitaminC"] = vitc
    if calories == NA:
        nutri["source"] = "No complete public nutrition table was verified for this fruit in the current research pass"
    return {
        "id": fid,
        "name": name,
        "scientificName": sci,
        "commonNames": [aka],
        "slug": slug,
        "shortDescription": taste,
        "fullDescription": f"{taste} {how}",
        "image": image,
        "category": "Fruit",
        "family": family,
        "genus": genus,
        "species": sci,
        "fruitType": "Fruit",
        "origin": origin,
        "nativeRegion": origin,
        "season": "Regional and seasonal",
        "availability": "Depends on country and harvest season",
        "shape": NA,
        "size": NA,
        "averageWeight": NA,
        "length": NA,
        "width": NA,
        "skinColor": NA,
        "fleshColor": NA,
        "texture": NA,
        "taste": taste,
        "aroma": NA,
        "seedType": NA,
        "numberOfSeeds": NA,
        "seedColor": NA,
        "seedSize": NA,
        "edibleParts": "Ripe flesh or pulp",
        "peelEdibility": NA,
        "peelThickness": NA,
        "ripenessIndicators": NA,
        "shelfLife": NA,
        "tags": tags,
        "aka": aka,
        "tasteNote": taste,
        "how": how,
        "source": source,
        "sourceUrl": source_url,
        "nutrition": nutri,
        "health": {
            "mainHealthBenefits": "General fruit nutrition only. This site does not give medical advice.",
            "consumptionPrecautions": "Eat ripe fruit. Check the original source before relying on a health claim.",
        },
        "varieties": [],
        "growing": {"plantType": "Fruit plant", "climate": "Mostly tropical or subtropical"},
        "storage": {"rawConsumption": "Usually eaten ripe and fresh"},
        "culinary": {"popularRecipes": ["Fresh fruit"]},
        "geo": {"nativeRegion": origin},
        "languages": names(english=name),
        "history": {"funFacts": [taste]},
        "related": [],
    }


def complete_record(fruit: dict) -> dict:
    image = fruit["image"]
    record = {
        "basicInformation": {
            "fruitId": fruit["id"],
            "fruitName": fruit["name"],
            "scientificName": fruit["scientificName"],
            "commonNames": fruit["commonNames"],
            "slug": fruit["slug"],
            "shortDescription": fruit["shortDescription"],
            "fullDescription": fruit["fullDescription"],
            "mainImage": image,
            "thumbnailImage": image,
            "galleryImages": [image],
            "fruitCategory": fruit["category"],
            "fruitFamily": fruit["family"],
            "fruitGenus": fruit["genus"],
            "fruitSpecies": fruit["species"],
            "fruitType": fruit["fruitType"],
            "origin": fruit["origin"],
            "nativeRegion": fruit["nativeRegion"],
            "season": fruit["season"],
            "availability": fruit["availability"],
            "status": "published",
        },
        "physicalCharacteristics": {
            "shape": fruit.get("shape"),
            "size": fruit.get("size"),
            "averageWeight": fruit.get("averageWeight"),
            "length": fruit.get("length"),
            "width": fruit.get("width"),
            "skinColor": fruit.get("skinColor"),
            "fleshColor": fruit.get("fleshColor"),
            "texture": fruit.get("texture"),
            "taste": fruit.get("taste") or fruit.get("tasteNote"),
            "aroma": fruit.get("aroma"),
            "seedType": fruit.get("seedType"),
            "numberOfSeeds": fruit.get("numberOfSeeds"),
            "seedColor": fruit.get("seedColor"),
            "seedSize": fruit.get("seedSize"),
            "edibleParts": fruit.get("edibleParts"),
            "peelEdibility": fruit.get("peelEdibility"),
            "peelThickness": fruit.get("peelThickness"),
            "ripenessIndicators": fruit.get("ripenessIndicators"),
            "shelfLife": fruit.get("shelfLife"),
        },
        "nutritionalInformation": fruit["nutrition"],
        "healthInformation": {
            "mainHealthBenefits": fruit["health"].get("mainHealthBenefits"),
            "antioxidantProperties": fruit["health"].get("antioxidantProperties"),
            "digestiveHealthBenefits": fruit["health"].get("digestiveHealthBenefits"),
            "heartHealthBenefits": fruit["health"].get("heartHealthBenefits"),
            "immuneSystemBenefits": fruit["health"].get("immuneSystemBenefits"),
            "skinHealthBenefits": fruit["health"].get("skinHealthBenefits"),
            "eyeHealthBenefits": fruit["health"].get("eyeHealthBenefits"),
            "boneHealthBenefits": fruit["health"].get("boneHealthBenefits"),
            "hydrationBenefits": fruit["health"].get("hydrationBenefits"),
            "dietaryFiberBenefits": fruit["health"].get("dietaryFiberBenefits"),
            "potentialAllergies": fruit["health"].get("potentialAllergies", "Fruit allergy is possible; stop eating if a reaction occurs."),
            "possibleSideEffects": fruit["health"].get("possibleSideEffects"),
            "consumptionPrecautions": fruit["health"].get("consumptionPrecautions"),
            "recommendedServingSize": fruit["health"].get("recommendedServingSize", "About 100 g, or one typical piece"),
            "researchReferences": [
                fruit["sourceUrl"],
                "https://en.wikipedia.org/wiki/" + fruit["name"].replace(" ", "_"),
            ],
        },
        "fruitVarieties": complete_varieties(fruit),
        "growingAndCultivation": {
            "plantType": fruit.get("growing", {}).get("plantType"),
            "plantHeight": fruit.get("growing", {}).get("plantHeight"),
            "climate": fruit.get("growing", {}).get("climate"),
            "temperature": fruit.get("growing", {}).get("temperature"),
            "soilType": fruit.get("growing", {}).get("soilType"),
            "soilPh": fruit.get("growing", {}).get("soilPh"),
            "waterRequirements": fruit.get("growing", {}).get("waterRequirements"),
            "sunlightRequirements": fruit.get("growing", {}).get("sunlightRequirements", "Full sun for most fruit crops"),
            "growingSeason": fruit.get("season"),
            "plantingSeason": fruit.get("growing", {}).get("plantingSeason"),
            "floweringPeriod": fruit.get("growing", {}).get("floweringPeriod"),
            "fruitingPeriod": fruit.get("growing", {}).get("fruitingPeriod"),
            "harvestingSeason": fruit.get("season"),
            "timeToFruit": fruit.get("growing", {}).get("timeToFruit"),
            "propagationMethod": fruit.get("growing", {}).get("propagationMethod"),
            "majorProducingCountries": fruit.get("growing", {}).get("majorProducingCountries"),
            "majorProducingStates": fruit.get("growing", {}).get("majorProducingStates"),
            "fertilizerRequirements": fruit.get("growing", {}).get("fertilizerRequirements"),
            "commonPests": fruit.get("growing", {}).get("commonPests"),
            "commonDiseases": fruit.get("growing", {}).get("commonDiseases"),
            "harvestingTechniques": fruit.get("growing", {}).get("harvestingTechniques"),
            "postHarvestHandling": fruit.get("growing", {}).get("postHarvestHandling"),
        },
        "storageAndConsumption": {
            "howToSelect": fruit.get("storage", {}).get("howToSelect"),
            "howToIdentifyRipeFruit": fruit.get("storage", {}).get("howToIdentifyRipeFruit"),
            "howToRipen": fruit.get("storage", {}).get("howToRipen"),
            "howToStore": fruit.get("storage", {}).get("howToStore"),
            "refrigerationRequirements": fruit.get("storage", {}).get("refrigerationRequirements"),
            "roomTemperatureStorage": fruit.get("storage", {}).get("roomTemperatureStorage"),
            "shelfLife": fruit.get("shelfLife"),
            "freezingInstructions": fruit.get("storage", {}).get("freezingInstructions"),
            "washingInstructions": "Wash the outside before cutting.",
            "peelingInstructions": fruit.get("storage", {}).get("peelingInstructions") or fruit.get("how"),
            "cuttingInstructions": fruit.get("how"),
            "rawConsumption": fruit.get("storage", {}).get("rawConsumption", "Yes, when ripe"),
            "cookedConsumption": fruit.get("storage", {}).get("cookedConsumption"),
            "dryingMethods": fruit.get("storage", {}).get("dryingMethods"),
        },
        "culinaryUses": {
            "popularRecipes": fruit.get("culinary", {}).get("popularRecipes"),
            "fruitJuices": fruit.get("culinary", {}).get("fruitJuices"),
            "smoothies": fruit.get("culinary", {}).get("smoothies"),
            "desserts": fruit.get("culinary", {}).get("desserts"),
            "salads": fruit.get("culinary", {}).get("salads"),
            "jamsAndJellies": fruit.get("culinary", {}).get("jamsAndJellies"),
            "pickles": fruit.get("culinary", {}).get("pickles"),
            "driedFruit": fruit.get("culinary", {}).get("driedFruit"),
            "traditionalDishes": fruit.get("culinary", {}).get("traditionalDishes"),
            "foodPairings": fruit.get("culinary", {}).get("foodPairings"),
            "beverageUses": fruit.get("culinary", {}).get("beverageUses"),
        },
        "geographicInformation": {
            "countryOfOrigin": fruit.get("geo", {}).get("countryOfOrigin") or fruit.get("origin"),
            "nativeCountries": fruit.get("geo", {}).get("nativeCountries"),
            "growingCountries": fruit.get("geo", {}).get("growingCountries"),
            "producingCountries": fruit.get("geo", {}).get("producingCountries") or fruit.get("growing", {}).get("majorProducingCountries"),
            "exportingCountries": fruit.get("geo", {}).get("exportingCountries"),
            "importingCountries": fruit.get("geo", {}).get("importingCountries"),
            "growingRegions": fruit.get("geo", {}).get("growingRegions") or fruit.get("nativeRegion"),
            "producingStates": fruit.get("geo", {}).get("producingStates"),
            "seasonalAvailabilityByCountry": fruit.get("geo", {}).get("seasonalAvailabilityByCountry"),
            "harvestCalendar": fruit.get("season"),
            "localNames": fruit.get("geo", {}).get("localNames") or fruit.get("commonNames"),
            "regionalNames": fruit.get("commonNames"),
        },
        "multilingualInformation": fruit.get("languages", names(english=fruit["name"])),
        "historyAndInterestingFacts": {
            "history": fruit.get("history", {}).get("history"),
            "etymology": fruit.get("history", {}).get("etymology"),
            "culturalSignificance": fruit.get("history", {}).get("culturalSignificance"),
            "traditionalUses": fruit.get("history", {}).get("traditionalUses"),
            "funFacts": fruit.get("history", {}).get("funFacts"),
            "rareVarieties": fruit.get("history", {}).get("rareVarieties"),
            "recordBreakingFacts": fruit.get("history", {}).get("recordBreakingFacts"),
            "commercialImportance": fruit.get("history", {}).get("commercialImportance"),
            "economicImportance": fruit.get("history", {}).get("economicImportance"),
            "environmentalImpact": fruit.get("history", {}).get("environmentalImpact"),
            "sustainabilityInformation": fruit.get("history", {}).get("sustainabilityInformation"),
        },
        "seoInformation": {
            "seoTitle": f"{fruit['name']} fruit information, taste, and origin",
            "metaDescription": fruit["shortDescription"],
            "metaKeywords": [fruit["name"], fruit["scientificName"], "fruit info"],
            "focusKeyword": fruit["name"].lower(),
            "secondaryKeywords": fruit["commonNames"],
            "canonicalUrl": f"/fruits/{fruit['slug']}",
            "ogTitle": f"{fruit['name']} | Fruit Info",
            "ogDescription": fruit["shortDescription"],
            "ogImage": image,
            "imageAltText": fruit["name"],
            "schemaMarkup": "Fruit",
            "relatedFruits": fruit.get("related", []),
            "faqQuestions": [f"What does {fruit['name']} taste like?"],
            "faqAnswers": [fruit.get("tasteNote") or fruit.get("taste")],
        },
        "dataManagement": {
            "dataSource": "Fitshortie public YouTube and Instagram posts, plus public botanical and nutrition references",
            "sourceUrl": fruit["sourceUrl"],
            "sourceReferenceId": fruit["id"],
            "verificationStatus": "partially_verified",
            "verifiedBy": "Fruit Info research pass",
            "lastVerifiedDate": NOW[:10],
            "createdAt": NOW,
            "updatedAt": NOW,
            "publishedAt": NOW,
            "status": "published",
            "featured": fruit["id"] in {"FRT-001", "FRT-002", "FRT-003", "FRT-014"},
            "popularityScore": 80 if fruit["id"] in {"FRT-001", "FRT-020", "FRT-021"} else 50,
        },
        "advancedWebsiteFeatures": {
            "fruitComparison": True,
            "nutritionCalculator": True,
            "seasonalFruitCalendar": True,
            "fruitDiscovery": True,
            "fruitIdentification": True,
            "relatedFruits": fruit.get("related", []),
            "similarFruits": fruit.get("related", []),
            "recommendedFruits": fruit.get("related", [])[:3],
            "userFavorites": False,
            "searchTags": fruit["tags"] + fruit["commonNames"] + [fruit["name"], fruit["scientificName"]],
            "filterAttributes": fruit["tags"],
            "fruitRatings": NA,
            "viewCount": 0,
        },
        "card": {
            "name": fruit["name"],
            "aka": fruit["aka"],
            "tags": fruit["tags"],
            "image": image,
            "taste": fruit.get("tasteNote") or fruit.get("taste"),
            "how": fruit["how"],
            "source": fruit["source"],
            "sourceUrl": fruit["sourceUrl"],
        },
    }
    return record


def main():
    fruits = [complete_record(item) for item in FRUITS]
    fruits.extend(complete_record(expand_more(row)) for row in MORE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schemaVersion": "1.0",
        "generatedAt": NOW,
        "fieldGroups": [
            "basicInformation",
            "physicalCharacteristics",
            "nutritionalInformation",
            "healthInformation",
            "fruitVarieties",
            "growingAndCultivation",
            "storageAndConsumption",
            "culinaryUses",
            "geographicInformation",
            "multilingualInformation",
            "historyAndInterestingFacts",
            "seoInformation",
            "dataManagement",
            "advancedWebsiteFeatures",
        ],
        "fruits": fruits,
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(fruits)} fruits to {OUT}")


if __name__ == "__main__":
    main()
