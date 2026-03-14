import random

def get_ndvi():

    ndvi = round(random.uniform(0.3, 0.9), 2)

    if ndvi > 0.7:
        health = "Healthy"
    elif ndvi > 0.5:
        health = "Moderate"
    else:
        health = "Poor"

    return ndvi, health