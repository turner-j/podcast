import os
import matplotlib.pyplot as plt
import pandas as pd
import geopandas as gpd

shapefile = os.path.expanduser(r'ne_10m_admin_0_countries.shp')

colors = 9
cmap = 'Reds'
figsize = (16, 10)

gdf = gpd.read_file(shapefile)[['NAME', 'NAME_LONG','geometry']].to_crs('+proj=robin')

df = pd.read_csv(r"geoloc_UnbiasedSci.csv",dtype={'col1': int, 'col2': str, 'col3': int})

df['Streams'] = df['Streams'].str.replace(',', '').astype(float)

# Plotting
fig, ax = plt.subplots(figsize=figsize)

gdf.plot(ax=ax, facecolor='none', edgecolor='black')

total_plays = df['Streams'].sum()

df["Percent of Plays"] = df['Streams'].div(total_plays)
merged = gdf.merge(df, left_on='NAME_LONG', right_on='Country')

merged.dropna().plot(
    column='Percent of Plays',
    cmap=cmap,
    scheme='quantiles',
    k=colors,
    legend=True,
    edgecolor='black',
    ax=ax,
    legend_kwds={'fontsize': 14}
)

legend = ax.get_legend()
if legend:
    quantile_labels = [f"Q{i+1}" for i in range(colors)]
    for text, label in zip(legend.get_texts(), quantile_labels):
        text.set_text(label)
        
ax.set_axis_off()
for spine in ax.spines.values():
    spine.set_edgecolor('white')

plt.show()
