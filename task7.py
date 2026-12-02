import pandas as pd

ds = pd.read_csv("anime-dataset-2023.csv")

ds['Score'] = pd.to_numeric(ds['Score'], errors='coerce')
ds = ds.dropna(subset=['Score'])

ds = ds[ds['Genres'] != 'UKNOWN']
ds['Genres'] = ds['Genres'].str.split(', ')

result = ds.explode('Genres').groupby('Genres')['Score'].mean().sort_values(ascending=False)

print(result.round(4))
