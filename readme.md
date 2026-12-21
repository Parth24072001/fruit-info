# Fruit Info

A fruit information site built from public fruit channels and checked against public taxonomy and nutrition references.

The website reads JSONL files:

- `data/fruits.jsonl` — one fruit record per line
- `data/sources.jsonl` — research sources
- `data/media.jsonl` — YouTube videos, Shorts, and Instagram posts

## Channel sources

- YouTube: [Fitshortie](https://www.youtube.com/channel/UC7vTq7aY0zIbr8a2Fa0a_Zw)
- Instagram: [@fitshortie](https://www.instagram.com/fitshortie/?hl=en)
- Instagram: [@miamifruit](https://www.instagram.com/miamifruit/?hl=en)
- Instagram: [@fruithuntersco](https://www.instagram.com/fruithuntersco/?hl=en)

Fitshortie remains the main tasting-note source. Miami Fruit and Fruit Hunters add public posts about rare tropical fruit grown and sold from South Florida.

## Research websites

These public sites were reviewed while improving the fruit records and website layout.

| # | Website | Link | What it contributed |
| -- | --- | --- | --- |
| 1 | FruitsDex | [https://fruitsdex.com/](https://fruitsdex.com/) | Sourced nutrition, taxonomy, and “where it comes from” fruit pages |
| 2 | TaamiBerry | [https://www.taamiberry.com/](https://www.taamiberry.com/) | Practical taste, season, comparison, and nutrition tools |
| 3 | FruitsInfo | [https://fruitsinfo.com/](https://fruitsinfo.com/) | Tropical and exotic fruit grouping, comparison, and origins |
| 4 | FruitLore | [https://fruitlore.com/](https://fruitlore.com/) | Season, ripeness, nutrition per 100 g, and how to use the fruit |
| 5 | FoodPrint | [https://foodprint.org/eating-sustainably/real-food-encyclopedia/fruits/](https://foodprint.org/eating-sustainably/real-food-encyclopedia/fruits/) | Fruit encyclopedia with growing and food-system context |
| 6 | Frutopedia | [https://frutopedia.com/en/](https://frutopedia.com/en/) | A-Z fruit catalog with nutrients |
| 7 | FruitGuides | [https://fruitguides.com/](https://fruitguides.com/) | Fruit directory with season and region notes |
| 8 | Freshie Fruit | [https://freshiefruit.com/](https://freshiefruit.com/) | Variety, origin, pairing, and season dimensions |
| 9 | Have A Plant | [https://fruitsandveggies.org/](https://fruitsandveggies.org/) | How to select, store, and serve produce |
| 10 | Fruit and Nut Cultivars Database | [https://www.fruitandnutlist.org/](https://www.fruitandnutlist.org/) | Cultivar names, origins, and descriptions |
| 11 | Orange Pippin | [https://www.orangepippin.com/](https://www.orangepippin.com/) | Variety tasting notes for apples, pears, plums, and cherries |
| 12 | Rare Fruit Council International | [https://www.rarefruit.org/](https://www.rarefruit.org/) | Rare and tropical fruit growing community |
| 13 | GBIF | [https://www.gbif.org/](https://www.gbif.org/) | Accepted scientific names for the original 26 fruits |
| 14 | Plants of the World Online | [https://powo.science.kew.org/](https://powo.science.kew.org/) | Accepted names and native range |
| 15 | USDA FoodData Central | [https://fdc.nal.usda.gov/](https://fdc.nal.usda.gov/) | Public nutrition tables per 100 g |
| 16 | FAO | [https://www.fao.org/](https://www.fao.org/) | Food and agriculture context |
| 17 | ICMR-NIN | [https://www.nin.res.in/](https://www.nin.res.in/) | Indian nutrition research and IFCT 2017 |

Starting references for the database: FruitsDex, USDA, GBIF, Kew, and ICMR-NIN.

## Catalog totals

These counts come from each site’s public catalog, sitemap, or A-Z list.

| Website | Catalog total | What was counted |
| --- | --- | --- |
| FruitLore | 405 | Fruits on [https://fruitlore.com/fruits/](https://fruitlore.com/fruits/) |
| FruitsDex | 105 | Fruit pages in the sitemap. The homepage also says 105 fruits. `/fruits/` itself returned 404. |
| FoodPrint | 65 | Entries on the fruits encyclopedia |
| Frutopedia | 117 | A-Z fruits on [https://frutopedia.com/en/fruits](https://frutopedia.com/en/fruits) |
| TaamiBerry | 241 | Fruit profiles in the paginated fruit index |
| FruitsInfo | 331 | Entries on the full fruits list |
| FruitGuides | 61 | Archived `/all` catalog from 22 Nov 2025. Live HTTPS failed from this environment. |
| Freshie | 37 | Culinary varieties, not 37 unique species |
| Have A Plant | 284 produce items, 118 fruits | Mixed fruit and vegetable A-Z list |
| Fruit and Nut Cultivars Database | 128 crops, 109 excluding rootstocks | Cultivar crops, including nuts |
| Orange Pippin | 1,426 varieties | Apples 801, crab-apples 75, pears 92, plums 75, cherries 263, flowering cherries 81, apricots 15, peaches 24 |
| Rare Fruit Council International | No fruit catalog | Tampa Bay chapter site is a club calendar |
| GBIF, Kew, USDA, FAO, ICMR-NIN | Not fruit catalogs | Taxonomy, nutrition, and agriculture references |

After merging duplicate names, `data/fruits.jsonl` now has **643** fruit records. The original 26 records were kept. New catalog fruits keep unknown nutrition and tasting fields empty.

## Competitor fruit pages checked

Each of the original 26 fruits was checked against the research websites above. A fruit card now links the matching pages that were found.

| Fruit | Pages combined |
| --- | --- |
| Durian | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, Kew, USDA |
| Mangosteen | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, Kew, USDA |
| Sapodilla | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Kew, USDA |
| Longan | FruitsDex, TaamiBerry, FruitLore, Frutopedia, Kew, USDA |
| Cempedak | FruitsDex, FruitLore, Frutopedia, Kew |
| Screwpine | FruitLore, Kew |
| Palmyra palm fruit | FruitLore, TaamiBerry ice apple, Kew |
| Snake fruit | FruitsDex salak, TaamiBerry, FruitLore, FruitsInfo, Kew |
| Dragon fruit | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Kew, USDA |
| Soursop | FruitsDex, TaamiBerry, FruitLore, Frutopedia, Kew, USDA |
| Tamarillo | FruitsDex, TaamiBerry, FruitLore, Frutopedia, Kew, USDA |
| Giant granadilla | FruitLore giant granadilla (`Passiflora quadrangularis`), Kew |
| Gac fruit | TaamiBerry, FruitLore, Kew |
| Jackfruit | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Kew, USDA |
| Egg fruit | TaamiBerry canistel, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Kew |
| Cupuaçu | FruitsDex, TaamiBerry, FruitLore, Frutopedia, Kew |
| Star apple | TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Kew, USDA |
| Custard apple | FruitsDex, TaamiBerry, FruitLore sugar-apple, Frutopedia sugar-apple, Kew, USDA |
| Rambutan | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, Kew, USDA |
| Guava | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FoodPrint, Have A Plant, Kew, USDA |
| Papaya | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Freshie, Have A Plant, Kew, USDA |
| Kwai muk | FruitLore, Kew |
| Wild banana | Kew only. Competitor banana pages describe commercial seedless bananas, so those notes were not copied. |
| Strawberry | FruitsDex, TaamiBerry, FruitLore, Frutopedia, Freshie, Have A Plant, Kew, USDA |
| Pomegranate | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Freshie, Have A Plant, FruitGuides, Kew, USDA |
| Pink coconut | FruitsDex, TaamiBerry, FruitLore, Frutopedia, FoodPrint, Have A Plant, Kew, USDA |

Orange Pippin covers apples, pears, plums, and cherries, so it had no matching page for these 26 fruits. Fruit and Nut Cultivars Database and Rare Fruit Council International were checked as community and cultivar references. FruitGuides dropped the connection during automated checks; the pomegranate page is still linked from search results.

Pomegranate example: [https://fruitsdex.com/fruits/pomegranate](https://fruitsdex.com/fruits/pomegranate) was combined with TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Freshie, Have A Plant, Kew, and USDA FDC 169134.

## What changed after this research

- Fruit records now load from JSONL instead of one JSON file.
- Every fruit has a GBIF accepted scientific name and species link.
- Every fruit now has a Kew POWO link and native range.
- Practical season, ripeness, selection, and storage notes were filled from FruitLore and Have A Plant where those pages matched the same fruit.
- History, culinary uses, and named varieties were added from FruitsDex and Frutopedia when the page matched the same species.
- Pomegranate now includes Kew native range, USDA sugars and micronutrients, aril anatomy, varieties, deseeding, storage, and culinary uses.
- Nutrition still follows verified USDA tables. Conflicting competitor calorie numbers were not copied.
- Each fruit card lists the competitor and scientific pages used for that fruit.
- The library can be browsed A to Z and searched by scientific name.
- Cards show scientific name, calories, and season.
- Comparison now includes season, fiber, potassium, origin, and storage.
- The nutrition calculator scales calories, fiber, vitamin C, and potassium.
- A guide section shows how to tell when fruit is ripe and how to store it.
- A sources section lists every research website above.
- Competitor catalogs were counted, and every missing catalog fruit was added to `data/fruits.jsonl`.

Unknown values stay empty and display as **Not available from current research**.

## Run locally

```bash
python3 -m http.server 8765
```

Then open [http://127.0.0.1:8765/index.html](http://127.0.0.1:8765/index.html).

## Rebuild the dataset

```bash
python3 scripts/build_fruit_data.py
python3 scripts/export_jsonl.py
python3 scripts/combine_sources.py
python3 scripts/expand_catalog.py
python3 scripts/clean_catalog_records.py
```

`build_fruit_data.py` writes the fruit records. `export_jsonl.py` then adds GBIF, Kew, and USDA fields and writes the source and media JSONL files. `combine_sources.py` adds verified competitor season, storage, culinary, variety, and source-link fields. `expand_catalog.py` adds every missing fruit from the competitor catalogs. `clean_catalog_records.py` merges duplicate catalog names and fills missing photos.

See `what-we-build.md` for the field list and `db-design.md` for the database design.
