from keybert import KeyBERT
import re
import pandas as pd 
import circlify
import matplotlib.pyplot as plt
import seaborn as sns
import os  # import os module
from wordcloud import WordCloud
import itertools
from cmap import Colormap
import matplotlib.cm as cm
import numpy as np

# Load data
ranks = pd.read_csv(r'MeetTheFluxers_EpisodeRankings_all-time2.csv')

first_col = ranks.columns[0]
ranks = ranks[~ranks[first_col].str.contains("Minisode")]
ranks["Episode Title"] = ranks["Episode Title"].str.extract(r'^(\d+):')
ranks = ranks.sort_values(by="Episode Title", ascending=True)

a = ranks["Rank"]
k = 3

res = list(itertools.chain(*[itertools.repeat(i, k) for i in a]))

# Choose colors
def get_colordict(palette,number,start):
    pal = list(sns.color_palette(palette=palette, n_colors=number).as_hex())
    color_d = dict(enumerate(pal, start=start))
    return color_d

folder = r"~\podcast\MtFscripts"

def getkeywords(param):
	with open(param, 'r') as file:
		text = file.read()

		# Remove speaker names
		text = re.sub(r'\b\w+:', ':', text)
		
		kw_model = KeyBERT()
		to_remove = ["walt", "eric","rob"]
		
		keywords = kw_model.extract_keywords(text,top_n=3,keyphrase_ngram_range=(1,1),use_mmr=True,diversity=0.2,stop_words=to_remove)
		return keywords

my_list = []
df = pd.DataFrame()

for root, _, files in os.walk(folder):
	for filename in files:
		num = re.sub(r'(episode|text|_)', '', filename)
		file_path = os.path.join(root, filename)
		keywrds = getkeywords(file_path)
		
		df2 = pd.DataFrame(keywrds, columns=["Keyword", "Semantic Similarity Score"])
		df2['episode_num'] = [num] * 3
		df = df._append(df2,ignore_index=True)

df = df.sort_values(by="episode_num", ascending=True)
df["Episode Ranking"] = res
df['Episode Ranking'] = 1 /df['Episode Ranking']

df.to_csv('MtF_wordcloudstats.csv', index=False)  

# Assign colors to keywords
word_freq = dict(zip(df["Keyword"], df["Episode Ranking"]))
color_scores = dict(zip(df["Keyword"], df["Semantic Similarity Score"]))

from matplotlib.colors import LinearSegmentedColormap

def truncate_colormap(cmap, minval=0.2, maxval=1.0, n=100):
    new_cmap = LinearSegmentedColormap.from_list(
        f"trunc({cmap.name},{minval:.2f},{maxval:.2f})",
        cmap(np.linspace(minval, maxval, n))
    )
    return new_cmap

colormap = truncate_colormap(cm.Blues, minval=0.2, maxval=1.0)

def color_func(word, font_size, position, orientation, random_state=None, **kwargs):
    score = color_scores.get(word, 0)
    rgba = colormap(score)
    r, g, b, _ = [int(255 * x) for x in rgba]
    return f"rgb({r}, {g}, {b})"

# Create word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white', color_func=color_func)\
    .generate_from_frequencies(word_freq)
    
fig, ax = plt.subplots(figsize=(10, 5))
im = ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")

sm = plt.cm.ScalarMappable(cmap=colormap)
sm.set_array([])
cbar = plt.colorbar(sm, ax=ax, orientation='vertical', shrink=0.7)
cbar.ax.tick_params(labelsize=14)
cbar.set_label('Semantic Similarity', fontsize=14)

plt.show()
