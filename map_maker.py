import numpy as np
import matplotlib.pyplot as plt
import pandas
import geopandas

# Läs in data
data = pandas.read_excel("Ornskoldvik.xlsx")
map = geopandas.read_file("geografiska-omraden.shp")

# Bearbeta data

# Konvertera koordinatsystem till SWEREF99
swe = map.to_crs(epsg=3006)

# Ta ut bounding box från kartan
bounds = swe.total_bounds  # [minx, miny, maxx, maxy]

# Filtrera bort observationer utanför kartområdet
data = data[
    (data['X'] >= bounds[0]) & (data['X'] <= bounds[2]) & (data['Y'] >= bounds[1]) & (data['Y'] <= bounds[3])
]

# Plotta kartan med alla larm
fig, ax = plt.subplots(figsize=(8, 8))
swe.plot(ax=ax, color='white', edgecolor='black')

color_map = {1: 'red', 2: 'pink', 3: 'plum', np.nan: 'gray'}

for prio, group in data.groupby('PRIO'):
    ax.scatter(group['X'], group['Y'], 
               color=color_map[prio], label=f'PRIO {prio}', s=1)
ax.legend()
ax.xaxis.set_visible(False)
ax.yaxis.set_visible(False)

plt.show();