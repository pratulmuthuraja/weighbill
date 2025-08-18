import sqlite3
from contextmanager import contextmanager

@contextmanager
def getDB():
    dbConnection = sqlite3.connect("truckScale.db")
    try:
        yield dbConnection
    finally:
        dbConnection.close()

def getRate (vehicle: str, load: bool) -> int:
    with getDB as dbConnection:
        dbCursor = dbConnection.cursor()
        cursor.execute("SELECT emptyRate, loadRate FROM vehicleRates WHERE vehicleType = ?", (vehicle,))
        result = dbCursor.fetchone()

    if not result:
        raise ValueError(f"vehicle Type '{vehicle}' not found")

    emptyRate, loadRate = result
    if load:
        return loadRate
    return emptyRate
