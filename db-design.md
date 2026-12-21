# Fruit Info database design

This file describes the database for the Fruit Info website. The current site stores fruit records in `data/fruits.jsonl`, with sources in `data/sources.jsonl` and media in `data/media.jsonl`. The tables below keep the same 14 field groups, and they also cover varieties, lists, sources, and website features.

Recommended engine: PostgreSQL. SQLite can use the same tables with `TEXT` in place of `JSONB` and `TIMESTAMPTZ`.

Unknown research values stay `NULL`. The website can show those as **Not available from current research**.

## Design goals

- One fruit has one row in `fruits`, plus one row in each detail table.
- Repeatable values such as common names, countries, recipes, and FAQs live in child tables.
- Varieties are separate records, because one fruit can have many cultivars.
- Source posts, videos, and reference sites stay linked to each fruit.
- Website features such as comparison, search tags, ratings, and favorites have their own tables.

## Entity relationship overview

```mermaid
erDiagram
    fruits ||--|| fruit_physical : has
    fruits ||--|| fruit_nutrition : has
    fruits ||--|| fruit_health : has
    fruits ||--o{ fruit_varieties : has
    fruits ||--|| fruit_growing : has
    fruits ||--|| fruit_storage : has
    fruits ||--|| fruit_culinary : has
    fruits ||--|| fruit_geography : has
    fruits ||--|| fruit_languages : has
    fruits ||--|| fruit_history : has
    fruits ||--|| fruit_seo : has
    fruits ||--|| fruit_data_management : has
    fruits ||--|| fruit_website_features : has
    fruits ||--o{ fruit_common_names : has
    fruits ||--o{ fruit_gallery_images : has
    fruits ||--o{ fruit_list_values : has
    fruits ||--o{ fruit_faqs : has
    fruits ||--o{ fruit_relations : related
    fruits ||--o{ fruit_sources : cited_by
    sources ||--o{ fruit_sources : used_in
    users ||--o{ user_favorites : saves
    fruits ||--o{ user_favorites : saved
    fruits ||--o{ fruit_ratings : rated
    users ||--o{ fruit_ratings : gives
```

## Table list

| Table | Purpose |
| --- | --- |
| `fruits` | Basic information and card fields |
| `fruit_common_names` | Common, local, and regional names |
| `fruit_gallery_images` | Main, thumbnail, and gallery images |
| `fruit_physical` | Physical characteristics |
| `fruit_nutrition` | Nutrition per 100 g |
| `fruit_health` | Health notes and precautions |
| `fruit_varieties` | Cultivar records |
| `fruit_growing` | Growing and cultivation |
| `fruit_storage` | Storage and consumption |
| `fruit_culinary` | Culinary uses |
| `fruit_geography` | Geographic information |
| `fruit_languages` | Multilingual names |
| `fruit_history` | History and interesting facts |
| `fruit_seo` | SEO fields |
| `fruit_data_management` | Source and verification fields |
| `fruit_website_features` | Feature flags and counters |
| `fruit_list_values` | Repeatable text lists |
| `fruit_faqs` | FAQ questions and answers |
| `fruit_relations` | Related, similar, and recommended fruits |
| `sources` | YouTube, Instagram, and reference sites |
| `fruit_sources` | Fruit-to-source links |
| `users` | Optional site users |
| `user_favorites` | Saved fruits |
| `fruit_ratings` | User ratings |

## 1. Basic information: `fruits`

| Column | Type | Notes |
| --- | --- | --- |
| `fruit_id` | `VARCHAR(20)` PK | Example: `FRT-001` |
| `fruit_name` | `VARCHAR(120)` NOT NULL | Display name |
| `scientific_name` | `VARCHAR(160)` | Botanical name |
| `slug` | `VARCHAR(160)` UNIQUE NOT NULL | URL slug |
| `short_description` | `TEXT` | Card summary |
| `full_description` | `TEXT` | Detail text |
| `main_image` | `TEXT` | Main image URL |
| `thumbnail_image` | `TEXT` | Thumbnail URL |
| `fruit_category` | `VARCHAR(80)` | Example: Tropical fruit |
| `fruit_family` | `VARCHAR(80)` | Example: Malvaceae |
| `fruit_genus` | `VARCHAR(80)` | Example: Durio |
| `fruit_species` | `VARCHAR(160)` | Example: Durio zibethinus |
| `fruit_type` | `VARCHAR(80)` | Berry, capsule, and so on |
| `origin` | `TEXT` | Place of origin |
| `native_region` | `TEXT` | Native region |
| `season` | `TEXT` | Main season |
| `availability` | `TEXT` | Market availability |
| `status` | `VARCHAR(30)` NOT NULL | `draft`, `published`, `archived` |
| `aka` | `VARCHAR(160)` | Card subtitle |
| `taste_note` | `TEXT` | Tasting note from the source post |
| `how_to_eat` | `TEXT` | How the fruit is opened or eaten |
| `created_at` | `TIMESTAMPTZ` NOT NULL | Record created |
| `updated_at` | `TIMESTAMPTZ` NOT NULL | Record updated |

Common names are stored in `fruit_common_names`. Gallery images are stored in `fruit_gallery_images`.

## 2. Physical characteristics: `fruit_physical`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK to `fruits` |
| `shape` | `TEXT` |
| `size` | `TEXT` |
| `average_weight` | `TEXT` |
| `length` | `TEXT` |
| `width` | `TEXT` |
| `skin_color` | `TEXT` |
| `flesh_color` | `TEXT` |
| `texture` | `TEXT` |
| `taste` | `TEXT` |
| `aroma` | `TEXT` |
| `seed_type` | `TEXT` |
| `number_of_seeds` | `TEXT` |
| `seed_color` | `TEXT` |
| `seed_size` | `TEXT` |
| `edible_parts` | `TEXT` |
| `peel_edibility` | `TEXT` |
| `peel_thickness` | `TEXT` |
| `ripeness_indicators` | `TEXT` |
| `shelf_life` | `TEXT` |

Text is used for size and weight because current research stores values such as `1.5 kg` and `15-30 cm`.

## 3. Nutritional information: `fruit_nutrition`

All nutrition values are for **100 g edible portion**.

| Column | Type | Notes |
| --- | --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK | |
| `serving` | `VARCHAR(80)` | Default: `per 100 g edible portion` |
| `source` | `TEXT` | Nutrition source note |
| `calories` | `NUMERIC(8,2)` | kcal |
| `energy` | `NUMERIC(8,2)` | kJ |
| `carbohydrates` | `NUMERIC(8,2)` | g |
| `natural_sugars` | `NUMERIC(8,2)` | g |
| `dietary_fiber` | `NUMERIC(8,2)` | g |
| `protein` | `NUMERIC(8,2)` | g |
| `total_fat` | `NUMERIC(8,2)` | g |
| `saturated_fat` | `NUMERIC(8,2)` | g |
| `monounsaturated_fat` | `NUMERIC(8,2)` | g |
| `polyunsaturated_fat` | `NUMERIC(8,2)` | g |
| `trans_fat` | `NUMERIC(8,2)` | g |
| `cholesterol` | `NUMERIC(8,2)` | mg |
| `water_content` | `NUMERIC(8,2)` | g |
| `vitamin_a` | `NUMERIC(10,3)` | |
| `vitamin_b1` | `NUMERIC(10,3)` | |
| `vitamin_b2` | `NUMERIC(10,3)` | |
| `vitamin_b3` | `NUMERIC(10,3)` | |
| `vitamin_b5` | `NUMERIC(10,3)` | |
| `vitamin_b6` | `NUMERIC(10,3)` | |
| `vitamin_b7` | `NUMERIC(10,3)` | |
| `vitamin_b9` | `NUMERIC(10,3)` | |
| `vitamin_b12` | `NUMERIC(10,3)` | |
| `vitamin_c` | `NUMERIC(10,3)` | mg |
| `vitamin_d` | `NUMERIC(10,3)` | |
| `vitamin_e` | `NUMERIC(10,3)` | |
| `vitamin_k` | `NUMERIC(10,3)` | |
| `calcium` | `NUMERIC(10,3)` | mg |
| `iron` | `NUMERIC(10,3)` | mg |
| `magnesium` | `NUMERIC(10,3)` | mg |
| `phosphorus` | `NUMERIC(10,3)` | mg |
| `potassium` | `NUMERIC(10,3)` | mg |
| `sodium` | `NUMERIC(10,3)` | mg |
| `zinc` | `NUMERIC(10,3)` | mg |
| `copper` | `NUMERIC(10,3)` | mg |
| `manganese` | `NUMERIC(10,3)` | mg |
| `selenium` | `NUMERIC(10,3)` | |
| `fluoride` | `NUMERIC(10,3)` | |
| `iodine` | `NUMERIC(10,3)` | |
| `glycemic_index` | `NUMERIC(6,2)` | |
| `glycemic_load` | `NUMERIC(6,2)` | |
| `antioxidants` | `TEXT` | |
| `carotenoids` | `TEXT` | |
| `polyphenols` | `TEXT` | |
| `organic_acids` | `TEXT` | |

The nutrition calculator reads `calories` and `vitamin_c` from this table and scales them by grams.

## 4. Health information: `fruit_health`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `main_health_benefits` | `TEXT` |
| `antioxidant_properties` | `TEXT` |
| `digestive_health_benefits` | `TEXT` |
| `heart_health_benefits` | `TEXT` |
| `immune_system_benefits` | `TEXT` |
| `skin_health_benefits` | `TEXT` |
| `eye_health_benefits` | `TEXT` |
| `bone_health_benefits` | `TEXT` |
| `hydration_benefits` | `TEXT` |
| `dietary_fiber_benefits` | `TEXT` |
| `potential_allergies` | `TEXT` |
| `possible_side_effects` | `TEXT` |
| `consumption_precautions` | `TEXT` |
| `recommended_serving_size` | `TEXT` |

Research references are stored in `fruit_sources`.

## 5. Fruit varieties: `fruit_varieties`

| Column | Type | Notes |
| --- | --- | --- |
| `variety_id` | `VARCHAR(30)` PK | Example: `VAR-DUR-01` |
| `fruit_id` | `VARCHAR(20)` FK NOT NULL | Parent fruit |
| `variety_name` | `VARCHAR(120)` NOT NULL | Cultivar name |
| `variety_image` | `TEXT` | |
| `scientific_name` | `VARCHAR(160)` | |
| `origin` | `TEXT` | |
| `skin_color` | `TEXT` | |
| `flesh_color` | `TEXT` | |
| `taste` | `TEXT` | |
| `texture` | `TEXT` | |
| `average_weight` | `TEXT` | |
| `size` | `TEXT` | |
| `seed_characteristics` | `TEXT` | |
| `season` | `TEXT` | |
| `growing_regions` | `TEXT` | |
| `special_characteristics` | `TEXT` | |
| `description` | `TEXT` | |

Index: `(fruit_id, variety_name)`.

## 6. Growing and cultivation: `fruit_growing`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `plant_type` | `TEXT` |
| `plant_height` | `TEXT` |
| `climate` | `TEXT` |
| `temperature` | `TEXT` |
| `soil_type` | `TEXT` |
| `soil_ph` | `TEXT` |
| `water_requirements` | `TEXT` |
| `sunlight_requirements` | `TEXT` |
| `growing_season` | `TEXT` |
| `planting_season` | `TEXT` |
| `flowering_period` | `TEXT` |
| `fruiting_period` | `TEXT` |
| `harvesting_season` | `TEXT` |
| `time_to_fruit` | `TEXT` |
| `propagation_method` | `TEXT` |
| `fertilizer_requirements` | `TEXT` |
| `common_pests` | `TEXT` |
| `common_diseases` | `TEXT` |
| `harvesting_techniques` | `TEXT` |
| `post_harvest_handling` | `TEXT` |

Producing countries and states are stored in `fruit_list_values`.

## 7. Storage and consumption: `fruit_storage`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `how_to_select` | `TEXT` |
| `how_to_identify_ripe_fruit` | `TEXT` |
| `how_to_ripen` | `TEXT` |
| `how_to_store` | `TEXT` |
| `refrigeration_requirements` | `TEXT` |
| `room_temperature_storage` | `TEXT` |
| `shelf_life` | `TEXT` |
| `freezing_instructions` | `TEXT` |
| `washing_instructions` | `TEXT` |
| `peeling_instructions` | `TEXT` |
| `cutting_instructions` | `TEXT` |
| `raw_consumption` | `TEXT` |
| `cooked_consumption` | `TEXT` |
| `drying_methods` | `TEXT` |

## 8. Culinary uses: `fruit_culinary`

Single notes stay on this table. Repeatable recipe lists go to `fruit_list_values`.

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `dried_fruit` | `TEXT` |
| `food_pairings` | `TEXT` |
| `beverage_uses` | `TEXT` |

List types for this group:

- `popular_recipes`
- `fruit_juices`
- `smoothies`
- `desserts`
- `salads`
- `jams_and_jellies`
- `pickles`
- `traditional_dishes`

## 9. Geographic information: `fruit_geography`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `country_of_origin` | `TEXT` |
| `growing_regions` | `TEXT` |
| `seasonal_availability_by_country` | `TEXT` |
| `harvest_calendar` | `TEXT` |

Country and name lists use `fruit_list_values` and `fruit_common_names`:

- `native_countries`
- `growing_countries`
- `producing_countries`
- `exporting_countries`
- `importing_countries`
- `producing_states`
- `local_names`
- `regional_names`

## 10. Multilingual information: `fruit_languages`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `english_name` | `VARCHAR(160)` |
| `hindi_name` | `VARCHAR(160)` |
| `gujarati_name` | `VARCHAR(160)` |
| `marathi_name` | `VARCHAR(160)` |
| `tamil_name` | `VARCHAR(160)` |
| `telugu_name` | `VARCHAR(160)` |
| `bengali_name` | `VARCHAR(160)` |
| `kannada_name` | `VARCHAR(160)` |
| `malayalam_name` | `VARCHAR(160)` |
| `punjabi_name` | `VARCHAR(160)` |
| `spanish_name` | `VARCHAR(160)` |
| `french_name` | `VARCHAR(160)` |
| `german_name` | `VARCHAR(160)` |
| `arabic_name` | `VARCHAR(160)` |
| `chinese_name` | `VARCHAR(160)` |
| `japanese_name` | `VARCHAR(160)` |
| `portuguese_name` | `VARCHAR(160)` |
| `russian_name` | `VARCHAR(160)` |

Search should look at these names as well as `fruits.fruit_name`.

## 11. History and interesting facts: `fruit_history`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `history` | `TEXT` |
| `etymology` | `TEXT` |
| `cultural_significance` | `TEXT` |
| `traditional_uses` | `TEXT` |
| `rare_varieties` | `TEXT` |
| `record_breaking_facts` | `TEXT` |
| `commercial_importance` | `TEXT` |
| `economic_importance` | `TEXT` |
| `environmental_impact` | `TEXT` |
| `sustainability_information` | `TEXT` |

Fun facts are stored in `fruit_list_values` with `list_type = 'fun_facts'`.

## 12. SEO information: `fruit_seo`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK |
| `seo_title` | `VARCHAR(180)` |
| `meta_description` | `TEXT` |
| `focus_keyword` | `VARCHAR(120)` |
| `canonical_url` | `TEXT` |
| `og_title` | `VARCHAR(180)` |
| `og_description` | `TEXT` |
| `og_image` | `TEXT` |
| `image_alt_text` | `VARCHAR(180)` |
| `schema_markup` | `TEXT` |

Meta keywords, secondary keywords, related fruits, and FAQs use child tables.

## 13. Data management: `fruit_data_management`

| Column | Type | Notes |
| --- | --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK | |
| `data_source` | `TEXT` | |
| `source_url` | `TEXT` | Primary source URL |
| `source_reference_id` | `VARCHAR(40)` | |
| `verification_status` | `VARCHAR(40)` | `unverified`, `partially_verified`, `verified` |
| `verified_by` | `VARCHAR(120)` | |
| `last_verified_date` | `DATE` | |
| `created_at` | `TIMESTAMPTZ` | |
| `updated_at` | `TIMESTAMPTZ` | |
| `published_at` | `TIMESTAMPTZ` | |
| `status` | `VARCHAR(30)` | |
| `featured` | `BOOLEAN` NOT NULL DEFAULT `FALSE` | |
| `popularity_score` | `INTEGER` NOT NULL DEFAULT `0` | |

## 14. Advanced website features: `fruit_website_features`

| Column | Type | Notes |
| --- | --- | --- |
| `fruit_id` | `VARCHAR(20)` PK, FK | |
| `fruit_comparison` | `BOOLEAN` NOT NULL DEFAULT `TRUE` | |
| `nutrition_calculator` | `BOOLEAN` NOT NULL DEFAULT `TRUE` | |
| `seasonal_fruit_calendar` | `BOOLEAN` NOT NULL DEFAULT `TRUE` | |
| `fruit_discovery` | `BOOLEAN` NOT NULL DEFAULT `TRUE` | |
| `fruit_identification` | `BOOLEAN` NOT NULL DEFAULT `TRUE` | |
| `user_favorites` | `BOOLEAN` NOT NULL DEFAULT `FALSE` | |
| `view_count` | `INTEGER` NOT NULL DEFAULT `0` | |

Search tags, filter attributes, related fruits, similar fruits, recommended fruits, and ratings use child tables.

## Shared child tables

### `fruit_common_names`

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `BIGSERIAL` PK | |
| `fruit_id` | `VARCHAR(20)` FK | |
| `name` | `VARCHAR(160)` NOT NULL | |
| `name_type` | `VARCHAR(30)` NOT NULL | `common`, `local`, `regional` |

Unique: `(fruit_id, name, name_type)`.

### `fruit_gallery_images`

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `BIGSERIAL` PK | |
| `fruit_id` | `VARCHAR(20)` FK | |
| `image_url` | `TEXT` NOT NULL | |
| `image_role` | `VARCHAR(20)` NOT NULL | `main`, `thumbnail`, `gallery` |
| `alt_text` | `VARCHAR(180)` | |
| `sort_order` | `INTEGER` NOT NULL DEFAULT `0` | |

### `fruit_list_values`

This table stores repeatable text values that belong to one fruit.

| Column | Type | Notes |
| --- | --- | --- |
| `id` | `BIGSERIAL` PK | |
| `fruit_id` | `VARCHAR(20)` FK | |
| `list_type` | `VARCHAR(60)` NOT NULL | See list types below |
| `value` | `TEXT` NOT NULL | |
| `sort_order` | `INTEGER` NOT NULL DEFAULT `0` | |

List types:

- `major_producing_countries`
- `major_producing_states`
- `popular_recipes`
- `fruit_juices`
- `smoothies`
- `desserts`
- `salads`
- `jams_and_jellies`
- `pickles`
- `traditional_dishes`
- `native_countries`
- `growing_countries`
- `producing_countries`
- `exporting_countries`
- `importing_countries`
- `producing_states`
- `fun_facts`
- `meta_keywords`
- `secondary_keywords`
- `search_tags`
- `filter_attributes`

Index: `(fruit_id, list_type)`.

### `fruit_faqs`

| Column | Type |
| --- | --- |
| `id` | `BIGSERIAL` PK |
| `fruit_id` | `VARCHAR(20)` FK |
| `question` | `TEXT` NOT NULL |
| `answer` | `TEXT` |
| `sort_order` | `INTEGER` NOT NULL DEFAULT `0` |

### `fruit_relations`

| Column | Type | Notes |
| --- | --- | --- |
| `fruit_id` | `VARCHAR(20)` FK | |
| `related_fruit_id` | `VARCHAR(20)` FK | |
| `relation_type` | `VARCHAR(30)` | `related`, `similar`, `recommended` |

Primary key: `(fruit_id, related_fruit_id, relation_type)`.

## Sources and website tables

### `sources`

| Column | Type | Notes |
| --- | --- | --- |
| `source_id` | `BIGSERIAL` PK | |
| `source_type` | `VARCHAR(30)` NOT NULL | `youtube`, `instagram`, `reference`, `nutrition` |
| `title` | `TEXT` | |
| `url` | `TEXT` NOT NULL UNIQUE | |
| `publisher` | `VARCHAR(160)` | Example: Fitshortie, USDA |

### `fruit_sources`

| Column | Type |
| --- | --- |
| `fruit_id` | `VARCHAR(20)` FK |
| `source_id` | `BIGINT` FK |
| `note` | `TEXT` |

Primary key: `(fruit_id, source_id)`.

### `users`

| Column | Type |
| --- | --- |
| `user_id` | `BIGSERIAL` PK |
| `display_name` | `VARCHAR(120)` |
| `email` | `VARCHAR(180)` UNIQUE |
| `created_at` | `TIMESTAMPTZ` NOT NULL |

### `user_favorites`

| Column | Type |
| --- | --- |
| `user_id` | `BIGINT` FK |
| `fruit_id` | `VARCHAR(20)` FK |
| `created_at` | `TIMESTAMPTZ` NOT NULL |

Primary key: `(user_id, fruit_id)`.

### `fruit_ratings`

| Column | Type | Notes |
| --- | --- | --- |
| `rating_id` | `BIGSERIAL` PK | |
| `fruit_id` | `VARCHAR(20)` FK | |
| `user_id` | `BIGINT` FK | |
| `rating` | `SMALLINT` NOT NULL | 1 to 5 |
| `created_at` | `TIMESTAMPTZ` NOT NULL | |

## Suggested indexes

- `fruits(slug)`
- `fruits(status, featured)`
- `fruits(fruit_name)`
- `fruit_languages(english_name)`
- `fruit_list_values(list_type, value)`
- `fruit_varieties(fruit_id)`
- `fruit_nutrition(calories)`

## How the current JSON maps to tables

| JSON group | Database home |
| --- | --- |
| `basicInformation` | `fruits`, `fruit_common_names`, `fruit_gallery_images` |
| `physicalCharacteristics` | `fruit_physical` |
| `nutritionalInformation` | `fruit_nutrition` |
| `healthInformation` | `fruit_health`, `fruit_sources` |
| `fruitVarieties` | `fruit_varieties` |
| `growingAndCultivation` | `fruit_growing`, `fruit_list_values` |
| `storageAndConsumption` | `fruit_storage` |
| `culinaryUses` | `fruit_culinary`, `fruit_list_values` |
| `geographicInformation` | `fruit_geography`, `fruit_list_values`, `fruit_common_names` |
| `multilingualInformation` | `fruit_languages` |
| `historyAndInterestingFacts` | `fruit_history`, `fruit_list_values` |
| `seoInformation` | `fruit_seo`, `fruit_faqs`, `fruit_relations`, `fruit_list_values` |
| `dataManagement` | `fruit_data_management`, `fruit_sources` |
| `advancedWebsiteFeatures` | `fruit_website_features`, `fruit_relations`, `fruit_list_values`, `user_favorites`, `fruit_ratings` |
| `card` | `fruits.aka`, `fruits.taste_note`, `fruits.how_to_eat`, `fruits.main_image` |

## Example SQL

```sql
CREATE TABLE fruits (
    fruit_id VARCHAR(20) PRIMARY KEY,
    fruit_name VARCHAR(120) NOT NULL,
    scientific_name VARCHAR(160),
    slug VARCHAR(160) NOT NULL UNIQUE,
    short_description TEXT,
    full_description TEXT,
    main_image TEXT,
    thumbnail_image TEXT,
    fruit_category VARCHAR(80),
    fruit_family VARCHAR(80),
    fruit_genus VARCHAR(80),
    fruit_species VARCHAR(160),
    fruit_type VARCHAR(80),
    origin TEXT,
    native_region TEXT,
    season TEXT,
    availability TEXT,
    status VARCHAR(30) NOT NULL DEFAULT 'draft',
    aka VARCHAR(160),
    taste_note TEXT,
    how_to_eat TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE fruit_varieties (
    variety_id VARCHAR(30) PRIMARY KEY,
    fruit_id VARCHAR(20) NOT NULL REFERENCES fruits(fruit_id) ON DELETE CASCADE,
    variety_name VARCHAR(120) NOT NULL,
    variety_image TEXT,
    scientific_name VARCHAR(160),
    origin TEXT,
    skin_color TEXT,
    flesh_color TEXT,
    taste TEXT,
    texture TEXT,
    average_weight TEXT,
    size TEXT,
    seed_characteristics TEXT,
    season TEXT,
    growing_regions TEXT,
    special_characteristics TEXT,
    description TEXT
);

CREATE TABLE fruit_nutrition (
    fruit_id VARCHAR(20) PRIMARY KEY REFERENCES fruits(fruit_id) ON DELETE CASCADE,
    serving VARCHAR(80) NOT NULL DEFAULT 'per 100 g edible portion',
    source TEXT,
    calories NUMERIC(8,2),
    energy NUMERIC(8,2),
    carbohydrates NUMERIC(8,2),
    natural_sugars NUMERIC(8,2),
    dietary_fiber NUMERIC(8,2),
    protein NUMERIC(8,2),
    total_fat NUMERIC(8,2),
    saturated_fat NUMERIC(8,2),
    monounsaturated_fat NUMERIC(8,2),
    polyunsaturated_fat NUMERIC(8,2),
    trans_fat NUMERIC(8,2),
    cholesterol NUMERIC(8,2),
    water_content NUMERIC(8,2),
    vitamin_a NUMERIC(10,3),
    vitamin_b1 NUMERIC(10,3),
    vitamin_b2 NUMERIC(10,3),
    vitamin_b3 NUMERIC(10,3),
    vitamin_b5 NUMERIC(10,3),
    vitamin_b6 NUMERIC(10,3),
    vitamin_b7 NUMERIC(10,3),
    vitamin_b9 NUMERIC(10,3),
    vitamin_b12 NUMERIC(10,3),
    vitamin_c NUMERIC(10,3),
    vitamin_d NUMERIC(10,3),
    vitamin_e NUMERIC(10,3),
    vitamin_k NUMERIC(10,3),
    calcium NUMERIC(10,3),
    iron NUMERIC(10,3),
    magnesium NUMERIC(10,3),
    phosphorus NUMERIC(10,3),
    potassium NUMERIC(10,3),
    sodium NUMERIC(10,3),
    zinc NUMERIC(10,3),
    copper NUMERIC(10,3),
    manganese NUMERIC(10,3),
    selenium NUMERIC(10,3),
    fluoride NUMERIC(10,3),
    iodine NUMERIC(10,3),
    glycemic_index NUMERIC(6,2),
    glycemic_load NUMERIC(6,2),
    antioxidants TEXT,
    carotenoids TEXT,
    polyphenols TEXT,
    organic_acids TEXT
);

CREATE TABLE fruit_list_values (
    id BIGSERIAL PRIMARY KEY,
    fruit_id VARCHAR(20) NOT NULL REFERENCES fruits(fruit_id) ON DELETE CASCADE,
    list_type VARCHAR(60) NOT NULL,
    value TEXT NOT NULL,
    sort_order INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX fruit_list_values_fruit_type_idx
    ON fruit_list_values (fruit_id, list_type);
```

The remaining detail tables follow the same pattern: `fruit_id` as the primary key and a foreign key to `fruits`.

## Load path from the current project

1. Keep `data/fruits.jsonl` as the research export, one fruit per line.
2. Keep `data/sources.jsonl` and `data/media.jsonl` for sources and posts.
3. Create the tables from this design.
4. Insert one `fruits` row per fruit.
5. Insert the matching detail rows and list values.
6. Point the website at the database when a backend is added.

Until that backend exists, the website can keep reading the JSONL files.
