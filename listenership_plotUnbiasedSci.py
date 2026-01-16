import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import cm
from datetime import datetime, timedelta
import matplotlib
import matplotlib.dates as mdates
from scipy.stats import pearsonr

# Load all-platform data
df = pd.read_csv(r"UnbiasedSci_alltime.csv",parse_dates=['releaseDate'],usecols=[1,2,3,4])
df = df.set_index('releaseDate')

monthly_df = df.resample('ME').sum()
monthly_df = monthly_df.dropna()

# Select colormap colors
cmap = matplotlib.colormaps['Reds']
colors = [cmap(i) for i in np.linspace(0.4, 0.8, 3)]

# Plotting
fig, ax = plt.subplots(facecolor='white')

ax.plot(monthly_df.index,monthly_df["plays"], label = 'Plays', linestyle='-',color=colors[1],linewidth=3)
ax.set_xlabel('Date',fontsize=14)
ax.set_ylabel('Streams & Downloads',fontsize=14)

# Print stats
time_num = pd.Series(df.index.view('int64'), index=df.index)
corr_coef, p_value = pearsonr(time_num, df['plays'])
print("Correlation coefficient:", corr_coef)
print("p-value:", p_value)

yearly_sum_df = df.resample('YE').sum()
time_num = pd.Series(yearly_sum_df.index.view('int64'), index=yearly_sum_df.index)
yearlycorr_coef, yearlyp_value = pearsonr(time_num, yearly_sum_df['plays'])
print("Yearly Correlation coefficient:", yearlycorr_coef)
print("p-value:", yearlyp_value)

time_num = pd.Series(monthly_df.index.view('int64'), index=monthly_df.index)
monthlycorr_coef, monthlyp_value = pearsonr(time_num, monthly_df['plays'])
print("Monthly Correlation coefficient:", monthlycorr_coef)
print("p-value:", monthlyp_value)

locator = mdates.YearLocator(base=1)
formatter = mdates.DateFormatter('%Y') 
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(formatter)

ax.tick_params(axis='x', labelsize=14)
ax.tick_params(axis='y', labelsize=14)

plt.tight_layout()
plt.show()
