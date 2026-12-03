import pandas as pd

ds = pd.read_csv('anime-dataset-2023.csv')

clean_ds = ds.copy()
clean_ds = clean_ds[(ds['Score'] != 'UNKNOWN') & (clean_ds['Genres'] != 'UNKNOWN')]

clean_ds['Score'] = clean_ds['Score'].astype(float)
clean_ds['Genres'] = clean_ds['Genres'].str.split(', ')

clean_ds = clean_ds.explode('Genres')
grouped = clean_ds.groupby('Genres')['Score']
grouped = grouped.mean().sort_values(ascending=False)
print(grouped.round(3))
