import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import cm
import matplotlib

# Load data
df = pd.read_csv(r"MtF_userstats.csv")

# Calculate percentages
df['Female'] = (df["Percent Female"] / 100) * df["Percent"]
df['Male'] = (df["Percent Male"] / 100) * df["Percent"]
df['Other'] = ((df["Unspecified"] / 100) + (df["Nonbinary"] / 100)) * df["Percent"]

# Pick colormap
viridis = matplotlib.colormaps['Blues']
colors = viridis(np.linspace(0.3,0.9,3))
female_color, male_color, other_color = colors

# Plotting
fig, ax = plt.subplots(facecolor='white')
ax.set_facecolor('white')

y_pos = np.arange(len(df["Age"]))

ax.barh(y_pos, df['Female'], color=female_color, label='Female')
ax.barh(y_pos, df['Male'], left=df['Female'], color=male_color, label='Male')
ax.barh(y_pos, df['Other'], left=df['Female'] + df['Male'], color=other_color, label='Other')

ax.set_yticks(y_pos)
ax.set_yticklabels(df["Age"],fontsize=14)
plt.xlabel('Percent',fontsize=14)
plt.ylabel('Age',fontsize=14)

max_total = (df['Female'] + df['Male'] + df['Other']).max()
ax.set_xlim(0,60)

for spine in ax.spines.values():
    spine.set_color('white')
    
ax.tick_params(axis='x', labelsize=12)
ax.tick_params(axis='y', labelsize=12)

plt.legend(fontsize=14,loc='lower right')
plt.tight_layout()
plt.show()
