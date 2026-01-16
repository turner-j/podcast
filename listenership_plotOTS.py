import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import cm
from datetime import datetime, timedelta
import matplotlib
import matplotlib.dates as mdates
from scipy.stats import pearsonr

# Load all-platform data
df = pd.read_csv(r"OnTheTrailOfScienceTracksAndTrajectories_StreamsAndDownloads_all-time.csv")

# Convert timestamps of '24:00:00' to '00:00:00' next day
def fix_midnight(s):
    if '24:00:00' in s:
        date_part = s.split(',')[0]
        return pd.to_datetime(date_part, format='%m/%d/%Y') + pd.Timedelta(days=1)
    return pd.to_datetime(s, format='%m/%d/%Y %H:%M:%S')

df['Time (UTC)'] = df['Time (UTC)'].apply(fix_midnight)
df.set_index('Time (UTC)', inplace=True)

# Select colormap colors
cmap = matplotlib.colormaps['Oranges']
colors = [cmap(i) for i in np.linspace(0.4, 0.8, 2)]

fig, ax = plt.subplots(facecolor='white')

ax.plot(df.index,df["Streams & Downloads"], label = 'Plays', linestyle='-',color=colors[0],linewidth=3)
ax.set_xlabel('Date',fontsize=14)

# Print stats
time_num = pd.Series(df.index.view('int64'), index=df.index)
corr_coef, p_value = pearsonr(time_num, df['Streams & Downloads'])
print("Correlation coefficient:", corr_coef)
print("p-value:", p_value)

monthly_df = df.resample('ME').mean()
monthly_df = monthly_df.dropna()
time_num = pd.Series(monthly_df.index.view('int64'), index=monthly_df.index)
corr_coef, p_value = pearsonr(time_num, monthly_df['Streams & Downloads'])
print("Monthly Correlation coefficient:", corr_coef)
print("Monthly p-value:", p_value)

locator = mdates.MonthLocator(interval=1)
formatter = mdates.DateFormatter('%b')
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)

ax.tick_params(axis='x', labelsize=14)
ax.tick_params(axis='y', labelsize=14)

plt.tight_layout()
plt.show()
