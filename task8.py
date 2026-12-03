import pandas as pd

ds = pd.read_csv('anime-dataset-2023.csv')

clean_ds = ds.copy()
clean_ds = clean_ds[(ds['Score'] != 'UNKNOWN') & (clean_ds['Name'] != 'UNKNOWN')]
clean_ds['Score'] = clean_ds['Score'].astype(float)

high_prc = clean_ds['Score'].quantile(0.75)
low_prc = clean_ds['Score'].quantile(0.25)

clean_ds['Words'] = clean_ds['Name'].str.lower().str.split()
clean_ds = clean_ds.explode('Words')
clean_ds = clean_ds.drop_duplicates(subset=['Name', 'Words'])
clean_ds = clean_ds[clean_ds['Words'].str.len() >= 3]

top_words = clean_ds[clean_ds['Score'] >= high_prc]
top_words = top_words['Words'].value_counts(normalize=True)
bad_words = clean_ds[clean_ds['Score'] <= low_prc]
bad_words = bad_words['Words'].value_counts(normalize=True)

result = top_words.sub(bad_words, fill_value=0).sort_values(ascending=False)
print(result.round(4))


