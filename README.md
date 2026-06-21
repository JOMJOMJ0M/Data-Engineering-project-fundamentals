# League of Legends Data Engineering Project

My attempt of a simple data engineering project to get used to the typical DE workflow. This was purely fore practicing core data engineering fundamentals using Python, PostgreSQL, raw JSON files, and SQL

The current version loads a raw League of legends-style JSON file into PostgreSQL tables and prevents duplicate inserts using primary keys, unique constraints and 'ON CONFLICT DO NOTHING'.

## Current Features
* Reads raw match data from a JSON file
* Parses nested participant data with Python
* Loads match-level data into a `matches` table
* Loads player-level data into a `participants` table
* Uses PostgreSQL constraints to ensure no duplicate entries
* Supports idempotent loading, meaning the loader can be run multiple times and the data will not be duplicated/corrupted
* Includes basic SQL queries for checking loaded data

## Project Structure

```text
league-de-proj/
  data/
    raw/
      matches/
        NA1_001.json
  scripts/
    read_json.py
    load_json_to_postgres.py
  sql/
    create_table.sql
  requirements.txt
  .gitignore
  README.md
```

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Database Setup

Create the PostgreSQL database:

```bash
sudo -u postgres createdb league_pipeline
```

Create the tables:

```bash
sudo -u postgres psql -d league_pipeline -f sql/create_table.sql
```

Grant privileges to the project user:

```bash
sudo -u postgres psql -d league_pipeline
```

Inside `psql`:

```sql
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO jomjom;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO jomjom;
\q
```

## Run the JSON Reader

```bash
python scripts/read_json.py
```

This prints the match ID, game mode, and participant champion information from the raw JSON file.

## Run the Loader

```bash
python scripts/load_json_to_postgres.py
```

Expected output:

```text
Loaded match NA1_001
```

## Verify the Data

Open PostgreSQL:

```bash
sudo -u postgres psql -d league_pipeline
```

Check the tables:

```sql
SELECT * FROM matches;
SELECT * FROM participants;
```

Expected result:

* `matches` should contain 1 row
* `participants` should contain 2 rows

Running the loader multiple times should not duplicate rows because the pipeline uses idempotent inserts.

## Data Engineering Concepts Practiced

* Raw data storage
* JSON parsing
* Python ingestion scripts
* PostgreSQL table design
* Primary keys
* Foreign keys
* Unique constraints
* Idempotent loading
* SQL validation queries

