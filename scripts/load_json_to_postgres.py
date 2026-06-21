import json
from pathlib import Path
import psycopg

PROJECT_ROOT = Path(__file__).resolve().parents[1]
json_path = PROJECT_ROOT / "data" / "raw" / "matches" / "NA1_001.json"

with open(json_path, "r") as f:
	match = json.load(f)

conn = psycopg.connect(
	host = "localhost",
	dbname = "league_pipeline",
	user = "jomjom",
	password ="password",
	port = 5432
)

with conn.cursor() as cur:
	cur.execute(
	"""
	INSERT INTO matches (match_id, game_duration_seconds, game_mode)
	VALUES (%s, %s, %s)
	ON CONFLICT (match_id) DO NOTHING;
	""",
	(
	match["match_id"],
	match["game_duration_seconds"],
	match["game_mode"]
	)
)
	for participant in match["participants"]:
        	cur.execute(
            	"""
            	INSERT INTO participants (
                	match_id,
                	summoner_name,
                	champion_name,
                	team_id,
        	        kills,
                	deaths,
	                assists,
        	        win
	            	)
	            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
	
		    ON CONFLICT (match_id, summoner_name, champion_name) DO NOTHING;
	            """,
            (
                match["match_id"],
                participant["summoner_name"],
                participant["champion_name"],
                participant["team_id"],
                participant["kills"],
                participant["deaths"],
                participant["assists"],
                participant["win"]
            )
        )

conn.commit()
conn.close()

print(f"Loaded match {match['match_id']}")

