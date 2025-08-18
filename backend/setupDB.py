import sqlite3

def createTable():
    dbConnection = sqlite3.connect("truckScale.db")
    dbCursor = dbConnection.cursor()

    dbCursor.execute('''
        CREATE TABLE IF NOT EXISTS vehicleRates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicleType TEXT UNIQUE NOT NULL,
            emptyRate INTEGER NOT NULL,
            loadRate INTEGER NOT NULL
        )
    ''')

    rates = [
        ('lorry30t', 60, 100),
        ('lorry40t', 60, 120),
        ('lorry50t', 60, 140),
        ('lorry60t', 70, 140),
        ('eicher5t', 60, 80),
        ('ace', 40, 60),
        ('van15t', 60, 100),
        ('tricycle', 30, 50),
        ('trailer', 100, 250)
    ]

    dbCursor.executemany('''
        INSERT OR REPLACE INTO vehicleRates (vehicleType, emptyRate, loadRate)
        VALUES (?, ?, ?)''', rates)

    dbConnection.commit()
    dbConnection.close()
    
    print("Rates Database Created and Populated")

if __name__ == "__main__":
    createTable()


