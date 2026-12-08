
import json
from decimal import Decimal

transformed_observations_india_gdp = []
transformed_observations_india_population = []


def read_file(file_name: str):
    """Read a World Bank JSON file and return its response."""
    with open(file_name, mode="r", encoding="utf-8") as file:
        data = json.load(file, parse_float=Decimal)
    return data


def normalize_text(value):
    """Convert empty strings to None."""
    if value == "":
        return None
    return value


# Process GDP data
data = read_file("data/raw/worldbank/india_gdp.json")

for d in data[1]:
    transformed_observation = {
        "country_id": 1,
        "indicator_id": 1,
        "year": int(d["date"]),
        "value": d["value"],
        "unit": normalize_text(d["unit"]),
        "obs_status": normalize_text(d["obs_status"]),
        "decimal": d["decimal"],
    }

    transformed_observations_india_gdp.append(transformed_observation)


# Process population data
data = read_file("data/raw/worldbank/india_population.json")

for d in data[1]:
    transformed_observation = {
        "country_id": 1,
        "indicator_id": 2,
        "year": int(d["date"]),
        "value": d["value"],
        "unit": normalize_text(d["unit"]),
        "obs_status": normalize_text(d["obs_status"]),
        "decimal": d["decimal"],
    }

    transformed_observations_india_population.append(transformed_observation)


print("GDP observations:", len(transformed_observations_india_gdp))
print("Population observations:", len(transformed_observations_india_population))

print("First GDP observation:", transformed_observations_india_gdp[0])
print("First population observation:", transformed_observations_india_population[0])

