import pandas as pd

ds = pd.read_csv('anime-dataset-2023.csv')
ds['Score'] = pd.to_numeric(ds['Score'], errors='coerce')

ds['Words'] = ds['Name'].str.lower().replace(r'[^a-z\s]', ' ', regex=True).str.split()

razbitie = ds[['Name', 'Score', 'Words']].explode('Words').dropna(subset='Words')
razbitie = razbitie.drop_duplicates(subset=['Name', 'Words'])
razbitie = razbitie[razbitie['Words'].str.len() >= 3]

top_high = ds['Score'].quantile(0.75)
top_low = ds['Score'].quantile(0.25)

luchie = razbitie[razbitie['Score'] >= top_high]['Words'].value_counts(normalize=True)
hudshie = razbitie[razbitie['Score'] <= top_low]['Words'].value_counts(normalize=True)

result = luchie.sub(hudshie, fill_value=0).sort_values(ascending=False)

print(result.head(15).round(5))
