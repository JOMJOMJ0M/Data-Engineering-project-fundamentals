DROP TABLE IF EXISTS participants;
DROP TABLE IF EXISTS matches;

CREATE TABLE matches(
	match_id TEXT PRIMARY KEY,
	game_duration_seconds INTEGER,
	game_mode TEXT
);

CREATE TABLE participants (
	participant_id SERIAL PRIMARY KEY,
	match_id TEXT REFERENCES matches(match_id),
	summoner_name TEXT,
	champion_name TEXT,
	team_id INTEGER,
	kills INTEGER,
	deaths INTEGER,
	assists INTEGER,
	win BOOLEAN,
	UNIQUE(match_id, summoner_name, champion_name)
);
