import pandas as pd

ds = pd.read_csv("anime-dataset-2023.csv")

ds['Genres'] = ds['Genres'].str.split(', ')
uniq_genres = ds['Genres'].explode().unique().tolist()
res = {i: [0.0, 0] for i in uniq_genres}

genres_column = ds['Genres'].tolist()
score_column = ds['Score'].tolist()

for i in range(len(score_column)):
    if score_column[i] == 'UNKNOWN':
        continue

    score = float(score_column[i])

    for genre in genres_column[i]:
        res[genre][0] += score
        res[genre][1] += 1

for genre, value in res.items():
    if value[1] > 0 and genre != 'UNKNOWN':
        print(f"{genre}: {value[0] / value[1]:.3}")
