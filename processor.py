import random

def calculate_ndwi(green, nir):
    return (green - nir) / (green + nir)

def estimate_pollution(current_ndwi, old_ndwi):
    change = old_ndwi - current_ndwi

    if change <= 0:
        return 10
    elif change < 0.2:
        return 40
    elif change < 0.4:
        return 70
    else:
        return 90

def simulate_bands():
    return random.uniform(0.2, 0.6), random.uniform(0.2, 0.6)