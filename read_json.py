import json
from decimal import Decimal

with open("data/raw/worldbank/india_gdp.json", "r", encoding="utf-8") as file:
    observations = json.load(file, parse_float=Decimal)

transformed_observations = []

for observation in observations[1]:
    year: int = int(observation["date"])
    value = observation["value"]
    unit = observation["unit"]
    if unit == "":
        unit = None
    obs_status = observation["obs_status"]
    if obs_status == "":
        obs_status = None
    decimal = observation["decimal"]
    transformed_observation = {
        "year": year,
        "value": value,
        "unit": unit,
        "obs_status": obs_status,
        "decimal": decimal,
    }
    transformed_observations.append(transformed_observation)

print(f"First Observation : {transformed_observations[0]}")
print(f"Total Observations : {len(transformed_observations)}")
