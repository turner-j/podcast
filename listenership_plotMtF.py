import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import cm
from datetime import datetime, timedelta
import matplotlib
import matplotlib.dates as mdates
from scipy.stats import pearsonr

# Load all-platform data
df = pd.read_csv(r"MeetTheFluxers_StreamsAndDownloads_all-time.csv")

# Convert timestamps of '24:00:00' to '00:00:00' next day
def parse_excel_datetime(dt_str):
    try:
        date_part, time_part = dt_str.split(',')
        date_part = date_part.strip()
        time_part = time_part.strip()

        if time_part.startswith("24:"):
            base_date = datetime.strptime(date_part, "%m/%d/%Y")
            return base_date + timedelta(days=1)
        else:
            return datetime.strptime(f"{date_part} {time_part}", "%m/%d/%Y %H:%M:%S")
    except Exception as e:
        print(f"Error parsing '{dt_str}': {e}")
        return pd.NaT
 
df.iloc[:, 0] = df.iloc[:, 0].apply(parse_excel_datetime)

# Select colormap colors
cmap = matplotlib.colormaps['Blues']
colors = [cmap(i) for i in np.linspace(0.4, 0.8, 2)]

# Plotting
fig, ax = plt.subplots(facecolor='white')

plt.plot(df["Time (UTC)"],df["Streams & Downloads"], label = 'Streams & Downloads', linestyle='-',color=colors[0],linewidth=3)
plt.ylabel('Streams & Downloads',fontsize=14)
ax.set_xlim(df['Time (UTC)'].iloc[0],df['Time (UTC)'].iloc[-1])

locator = mdates.MonthLocator(interval=1)
formatter = mdates.DateFormatter('%b')
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)

ax.tick_params(axis='x', labelsize=14)
ax.tick_params(axis='y', labelsize=14)

plt.tight_layout()
plt.show()

df.set_index('Time (UTC)', inplace=True)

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
