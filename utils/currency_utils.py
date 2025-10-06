import random

def get_random_rate(moeda):
    rates = {
        "dolar": random.uniform(5.0, 6.0),
        "euro": random.uniform(6.0, 7.0),
        "iene": random.uniform(0.03, 0.05)
    }
    return rates.get(moeda.lower(), 1.0)