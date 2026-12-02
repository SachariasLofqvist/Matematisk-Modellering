import geopandas as gpd
import matplotlib.pyplot as plt

# Läs in shape-filen
karta = gpd.read_file("geografiska-omraden.shp")

# Skriv ut textinformationen (attributen) i filen, t.ex. kommunnamn eller zoner
print("Innehåll och attribut:")
print(karta.head())

# Skriv ut min/max-koordinaterna
print("\nBounding box:", karta.total_bounds)

# Plotta enbart kartan för att se formen
karta.plot(color='lightblue', edgecolor='black')
plt.title("Geografiskt område i shape-filen")
plt.show()