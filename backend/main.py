from fastapi import FastAPI
from billing import getRate

app = FastAPI()

isLoad = {"true": True, "false": False}

@app.get("/")
def root():
    return {"Hello": "World"}

@app.get("/price/{vehicle}/{load}")
def getPrice (vehicle, load):
    price = getRate(vehicle, isLoad[load.lower()])
    return {"Price": price}

# TODO: Connect to Database


# TODO: POST method to generate and store the bill


# TODO: Connect Backend and Front-Enid
