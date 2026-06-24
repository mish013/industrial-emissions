import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data.csv")

# column 
df.columns = df.columns.str.strip()

numeric_cols = ["gdp", "coal_co2", "oil_co2", "gas_co2"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Countries 
countries = ["United Kingdom", "United States", "China", "India"]

#  total CO2
df["total_co2"] = df["coal_co2"] + df["oil_co2"] + df["gas_co2"]

# carbon intensity
df["co2_intensity"] = df["total_co2"] / df["gdp"]

# rows 
df = df.dropna(subset=["year", "total_co2", "co2_intensity"])

# fuel breakdown graph
plt.figure(figsize=(10, 6))

for country in countries:
    temp = df[df["country"] == country].sort_values("year")

    plt.plot(temp["year"], temp["coal_co2"], label=f"{country} Coal")
    plt.plot(temp["year"], temp["oil_co2"], label=f"{country} Oil")
    plt.plot(temp["year"], temp["gas_co2"], label=f"{country} Gas")

plt.title("CO₂ Emissions by Fuel Type")
plt.xlabel("Year")
plt.ylabel("CO₂ Emissions")
plt.legend()
plt.grid(True)
plt.savefig("fuel_breakdown.png", bbox_inches="tight")
plt.show()


# Total CO2 graph

plt.figure(figsize=(10, 6))

for country in countries:
    temp = df[df["country"] == country].sort_values("year")

    plt.plot(temp["year"], temp["total_co2"], label=country)

plt.title("Total CO₂ Emissions")
plt.xlabel("Year")
plt.ylabel("Total CO₂")
plt.legend()
plt.grid(True)
plt.savefig("total_co2_emissions.png", bbox_inches="tight")
plt.show()


# Carbon Intensity graph

plt.figure(figsize=(10, 6))

for country in countries:
    temp = df[df["country"] == country].sort_values("year")

    plt.plot(temp["year"], temp["co2_intensity"], label=country)

plt.title("Carbon Intensity (CO₂ / GDP)")
plt.xlabel("Year")
plt.ylabel("CO₂ per GDP")
plt.legend()
plt.grid(True)
plt.savefig("carbon_intensity.png", bbox_inches="tight")
plt.show()

# summary statistics

print("\nAverage Carbon Intensity")

for country in countries:
    temp = df[df["country"] == country]

    print(
        country,
        round(temp["co2_intensity"].mean(), 6)
    )