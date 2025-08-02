from fastapi import FastAPI
from backend.billing import getRate

app = FastAPI()

isLoad = {"true": True, "false": False}

@app.get("/")
def root():
    return {"Hello": "World"}

@app.get("/price/{vehicle}/{load}")
def getPrice (vehicle, load):
    price = getRate(vehicle, isLoad[load.lower()])
    return {"Price": price}

