import sqlite3

# Verbindung zur DB öffnen
conn = sqlite3.connect("HallofFame.sqlite")
cursor = conn.cursor()

# Testabfrage
#cursor.execute("SELECT go.ObjectId, go.GameId, go.PlayerObjectId, go.Type, go.Name, go.PlotIndex, gp.LeaderName, gp.CivilizationName, gp.Score, gp.PlayerId, gp.TeamId FROM GameObjects AS go LEFT JOIN (SELECT * FROM GamePlayers WHERE isAi = 0) AS gp ON go.PlayerObjectId = gp.PlayerObjectId ORDER BY go.PlayerObjectId ASC;")
#rows = cursor.fetchall()


def meiste_staedte_zur_endzeit():
	# Anzahl an Städten, Name der Spielerin, Name der Zivilisation, PlayerObjectId
    cursor.execute("WITH latestGameId AS (SELECT max(GameId) AS maxId FROM GameObjects) "
				   "SELECT count(go.Name) AmountOfCities, gp.LeaderName, gp.CivilizationName, gp.PlayerObjectId "
				   "FROM GameObjects as go "
				   "LEFT JOIN GamePlayers as GP ON go.PlayerObjectId = gp.PlayerObjectId "
				   "WHERE go.Type = 'City' "
				   "GROUP BY gp.PlayerObjectId "
				   "HAVING go.GameId = "
				   "	(SELECT * FROM latestGameId) AND AmountOfCities = "
				   "		(SELECT max(namecount) "
				   "		FROM ("
				   "			SELECT count(Name) namecount "
				   "			FROM GameObjects "
				   "			WHERE GameId = "
				   "				(SELECT * "
				   "				FROM latestGameId) "
				   "			GROUP BY PlayerObjectId))"
				   "ORDER BY AmountOfCities DESC;")
    result = cursor.fetchall()
    return result

def erste_r_von_hinten():
	# Name der Spielerin, Score, GameID
	cursor.execute(
		"WITH latestGameId AS (SELECT max(GameId) AS maxId FROM GameObjects) "
		"SELECT gp.LeaderName, gp.Score, go.GameId "
		"FROM GameObjects as go "
		"LEFT JOIN GamePlayers as gp ON go.PlayerObjectId = gp.PlayerObjectId "
		"WHERE GameId = ("
		"SELECT * FROM latestGameId)"
		"AND gp.IsAI = 0 "
		"AND gp.Score = (	"
		"	SELECT min(Score) 	"
		"	FROM (		"
		"		SELECT gp.Score 		"
		"		FROM GamePlayers as GP		"
		"		LEFT JOIN GameObjects as go	ON gp.PlayerObjectId = go.PlayerObjectId	"
		"		WHERE gp.IsAI = 0		"
		"		AND go.GameId = "
		"			(SELECT * "
		"			FROM latestGameId)		"
		"		)	"
		"	)"
		"GROUP BY gp.PlayerObjectId"
	)
	return cursor.fetchall()

def underdog():
	# Name der Spielerin, Score, GameID
	cursor.execute("WITH latestGameId AS (SELECT max(GameId) AS maxId FROM GameObjects) "
				   "SELECT gp.LeaderName, gp.Score, go.GameId"
				   "FROM GameObjects as go "
				   "LEFT JOIN GamePlayers as gp ON go.PlayerObjectId = gp.PlayerObjectId  "
				   "WHERE GameId = (SELECT * "
				   "				FROM latestGameId) "
				   "AND gp.IsAI = 0 "
				   "AND gp.Score = ( "
				   "	SELECT max(Score)  "
				   "	FROM ( "
				   "		SELECT gp.Score  "
				   "		FROM GamePlayers as GP "
				   "		LEFT JOIN GameObjects as go ON gp.PlayerObjectId = go.PlayerObjectId "
				   "		WHERE gp.IsAI = 0 "
				   "		AND go.GameId = (SELECT * FROM latestGameId) "
				   "		) "
				   "	) "
				   "GROUP BY gp.PlayerObjectId")
	return cursor.fetchall()


rows = meiste_staedte_zur_endzeit()
print("Meiste Städte zur Endzeit: ")
for row in rows:
    print(row)

print("Erste:r von hinten: ")
for row in erste_r_von_hinten():
	print(row)

print("Underdog: ")
for row in underdog():
	print(row)

conn.close()