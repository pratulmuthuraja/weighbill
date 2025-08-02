vehicleEmptyRate = {
    "lorry_30t": 60, 
    "lorry_40t": 60, 
    "lorry_50t": 60, 
    "lorry_50t": 70, 
    "eicher_5t": 60, 
    "ace": 40, 
    "van_15t": 60, 
    "tricycle": 30,
    "trailer": 100
}

vehicleLoadRate = {
    "lorry_30t": 100, 
    "lorry_40t": 120, 
    "lorry_50t": 130, 
    "lorry_50t": 140, 
    "eicher_5t": 80, 
    "ace": 60, 
    "van_15t": 100, 
    "tricycle": 50,
    "trailer": 250
}

def getRate (vehicle: str, load: bool) -> int:
    print (load)
    if load:
        return vehicleLoadRate[vehicle]
    else:
        return vehicleEmptyRate[vehicle]

