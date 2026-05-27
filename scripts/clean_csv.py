import pandas as pd

df = pd.read_csv('hyd_geo_data.csv')

print(f"Initial record count: {len(df)}")

df = df.drop_duplicates(subset=['name' , 'lat' ,'lon'])

df['name'] = df['name'].str.strip().str.title()

df = df[df['name'] != 'Unnamed']

df = df.drop_duplicates(subset=['name' , 'category'])

print(f"Clenaed record count: {len(df)}")

df.to_csv('hyd_geo_data_cleaned.csv',index = False)

print("Daat cleaned and saevd to hyd_geo_data_cleaned.csv")

