# What we built

Fruit Info is a one-page website that collects fruit names, tasting notes, photos, YouTube videos, Shorts, and Instagram posts from public Fitshortie channels.

The site lives in `index.html` and loads fruit records from `data/fruits.jsonl`. Sources and media also live in JSONL files. The database design for those records is in `db-design.md`. After the catalog pass, the JSONL library holds 643 fruits from the competitor catalogs listed in `readme.md`.

## Sources

These links come from `readme.md`:

- YouTube: [Fitshortie](https://www.youtube.com/channel/UC7vTq7aY0zIbr8a2Fa0a_Zw)
- Instagram: [@fitshortie](https://www.instagram.com/fitshortie/?hl=en)
- Instagram: [@miamifruit](https://www.instagram.com/miamifruit/?hl=en)
- Instagram: [@fruithuntersco](https://www.instagram.com/fruithuntersco/?hl=en)

Fitshortie posts, videos, and Shorts by Simon and Tina remain the main tasting-note source. Miami Fruit and Fruit Hunters posts are also linked.

`readme.md` lists the public fruit reference sites reviewed for this update, including FruitsDex, TaamiBerry, FruitLore, Frutopedia, FruitsInfo, FoodPrint, Freshie, Have A Plant, USDA FoodData Central, GBIF, Plants of the World Online, and ICMR-NIN. Each fruit card now links the matching competitor pages for that fruit.

## What the website shows

Open the site through a local server. The page has these sections:

1. **Hero** — project intro, channel links, and a Fitshortie video thumbnail
2. **About** — Simon and Tina, the fruit hunters behind Fitshortie
3. **Fruit library** — catalog fruit cards with photos, scientific names, taste notes, calories, and season
4. **Fruit tools** — comparison, nutrition calculator, and seasonal calendar
5. **Guides** — how to tell when fruit is ripe and how to store it
6. **YouTube videos** — recent Fitshortie uploads with thumbnails
7. **YouTube Shorts** — short fruit openings and tastings
8. **Instagram** — public captions from @fitshortie, @miamifruit, and @fruithuntersco
9. **Research sources** — the encyclopedia and scientific sites used to check the records

Each fruit card opens a detail view with:

- fruit photo
- tasting note from the original post or video
- how they open or eat the fruit
- a link to the source video or Instagram post
- links to the competitor and scientific pages used for that fruit
- the complete fruit information fields listed below

## Complete fruit information fields

Every fruit record in `data/fruits.jsonl` uses these 14 groups.

### 1. Basic Information

Fruit ID, Fruit Name, Scientific Name, Common Names, Slug, Short Description, Full Description, Main Image, Thumbnail Image, Gallery Images, Fruit Category, Fruit Family, Fruit Genus, Fruit Species, Fruit Type, Origin, Native Region, Season, Availability, Status

### 2. Physical Characteristics

Shape, Size, Average Weight, Length, Width, Skin Color, Flesh Color, Texture, Taste, Aroma, Seed Type, Number of Seeds, Seed Color, Seed Size, Edible Parts, Peel Edibility, Peel Thickness, Ripeness Indicators, Shelf Life

### 3. Nutritional Information

Calories, Energy, Carbohydrates, Natural Sugars, Dietary Fiber, Protein, Total Fat, Saturated Fat, Monounsaturated Fat, Polyunsaturated Fat, Trans Fat, Cholesterol, Water Content, Vitamin A, Vitamin B1, Vitamin B2, Vitamin B3, Vitamin B5, Vitamin B6, Vitamin B7, Vitamin B9, Vitamin B12, Vitamin C, Vitamin D, Vitamin E, Vitamin K, Calcium, Iron, Magnesium, Phosphorus, Potassium, Sodium, Zinc, Copper, Manganese, Selenium, Fluoride, Iodine, Glycemic Index, Glycemic Load, Antioxidants, Carotenoids, Polyphenols, Organic Acids

### 4. Health Information

Main Health Benefits, Antioxidant Properties, Digestive Health Benefits, Heart Health Benefits, Immune System Benefits, Skin Health Benefits, Eye Health Benefits, Bone Health Benefits, Hydration Benefits, Dietary Fiber Benefits, Potential Allergies, Possible Side Effects, Consumption Precautions, Recommended Serving Size, Research References

### 5. Fruit Varieties

Variety ID, Variety Name, Variety Image, Scientific Name, Origin, Skin Color, Flesh Color, Taste, Texture, Average Weight, Size, Seed Characteristics, Season, Growing Regions, Special Characteristics, Description

### 6. Growing and Cultivation

Plant Type, Plant Height, Climate, Temperature, Soil Type, Soil pH, Water Requirements, Sunlight Requirements, Growing Season, Planting Season, Flowering Period, Fruiting Period, Harvesting Season, Time to Fruit, Propagation Method, Major Producing Countries, Major Producing States, Fertilizer Requirements, Common Pests, Common Diseases, Harvesting Techniques, Post-Harvest Handling

### 7. Storage and Consumption

How to Select, How to Identify Ripe Fruit, How to Ripen, How to Store, Refrigeration Requirements, Room Temperature Storage, Shelf Life, Freezing Instructions, Washing Instructions, Peeling Instructions, Cutting Instructions, Raw Consumption, Cooked Consumption, Drying Methods

### 8. Culinary Uses

Popular Recipes, Fruit Juices, Smoothies, Desserts, Salads, Jams and Jellies, Pickles, Dried Fruit, Traditional Dishes, Food Pairings, Beverage Uses

### 9. Geographic Information

Country of Origin, Native Countries, Growing Countries, Producing Countries, Exporting Countries, Importing Countries, Growing Regions, Producing States, Seasonal Availability by Country, Harvest Calendar, Local Names, Regional Names

### 10. Multilingual Information

English Name, Hindi Name, Gujarati Name, Marathi Name, Tamil Name, Telugu Name, Bengali Name, Kannada Name, Malayalam Name, Punjabi Name, Spanish Name, French Name, German Name, Arabic Name, Chinese Name, Japanese Name, Portuguese Name, Russian Name

### 11. History and Interesting Facts

History, Etymology, Cultural Significance, Traditional Uses, Fun Facts, Rare Varieties, Record-Breaking Facts, Commercial Importance, Economic Importance, Environmental Impact, Sustainability Information

### 12. SEO Information

SEO Title, Meta Description, Meta Keywords, Focus Keyword, Secondary Keywords, Canonical URL, OG Title, OG Description, OG Image, Image Alt Text, Schema Markup, Related Fruits, FAQ Questions, FAQ Answers

### 13. Data Management

Data Source, Source URL, Source Reference ID, Verification Status, Verified By, Last Verified Date, Created At, Updated At, Published At, Status, Featured, Popularity Score

### 14. Advanced Website Features

Fruit Comparison, Nutrition Calculator, Seasonal Fruit Calendar, Fruit Discovery, Fruit Identification, Related Fruits, Similar Fruits, Recommended Fruits, User Favorites, Search Tags, Filter Attributes, Fruit Ratings, View Count

Unknown values stay empty in the dataset and show as **Not available from current research** on the site. The generator is `scripts/build_fruit_data.py`.

## Fruit library

- Durian
- Mangosteen
- Sapodilla
- Longan
- Cempedak
- Screwpine
- Palmyra palm fruit
- Snake fruit
- Dragon fruit
- Soursop
- Tamarillo
- Giant granadilla
- Gac fruit
- Jackfruit
- Egg fruit
- Cupuaçu
- Star apple
- Custard apple
- Rambutan
- Guava
- Papaya
- Kwai muk
- Wild banana
- Strawberry
- Pomegranate
- Pink coconut

The fruit library also has search, A-to-Z browsing, and filters: All, Sweetest, Weirdest, Bali, Southeast Asia, Americas, and A to Z.

## YouTube videos on the site

- This Fruit Is Worth the Hype
- This Fruit Has the Brightest Colors
- Top 10 Fruits That Changed Everything For Me
- This Fruit Is More Beautiful Inside
- 3 Fruits That Taste Better Than They Look
- Top 10 Fruits That Are Impossible To Forget
- This Fruit Is Nature's Candy
- This Fruit Is a True Tropical Gem
- The Most Incredible Fruits Worth Trying

## YouTube Shorts on the site

- The Most Amazing Fruit In The World
- Brown Sugar Fruit
- Top 5 Sweetest Fruits
- This fruit tastes like alcohol!

## Instagram posts on the site

- Top 5 Fruits In Bali
- Top 5 Fruits
- TOP 9 Fruits in Vietnam
- Top 5 weirdest fruits
- Top 5 Fruits In Costa Rica
- Top 3 Fruits High In Iron
- Know thy Artocarpus
- Brown sugar fruit

## How to open it

1. From this folder, run `python3 -m http.server 8765`
2. Visit [http://127.0.0.1:8765/index.html](http://127.0.0.1:8765/index.html)

To rebuild the dataset after editing the generator:

```bash
python3 scripts/build_fruit_data.py
python3 scripts/export_jsonl.py
python3 scripts/combine_sources.py
python3 scripts/expand_catalog.py
python3 scripts/clean_catalog_records.py
```

The planned database tables, keys, and JSON mapping are documented in `db-design.md`.

## Notes

- Tasting notes are the creators’ own descriptions from public posts and videos.
- Fitshortie says they are not doctors. This site is not medical advice.
- Fruit photos come from Wikimedia Commons. Video images come from YouTube thumbnails.
- Every card and media item links back to the original YouTube or Instagram source.
- Nutrition values are included only where a public table was verified. Other nutrition fields stay empty.
