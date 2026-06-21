import json
from pathlib import Path

json_path = Path("data/raw/matches/NA1_001.json")

with open(json_path, "r") as f:
    match = json.load(f)

print("Match ID:", match["match_id"])
print("Game mode:", match["game_mode"])

for participant in match["participants"]:
    print(participant["summoner_name"], "played", participant["champion_name"])
