import pandas as pd

# Load raw data
df = pd.read_csv("data/car_prices.csv")

print("Original rows:", len(df))  #len-check rows

# Simpan salinan tarikh asal
df['saledate_raw'] = df['saledate']

# Remove missing selling price and sale date
df = df.dropna(subset=['sellingprice', 'saledate'])


# Fill missing categorical values
categorical_columns = [
    'make',
    'model',
    'trim',
    'body',
    'transmission',
    'color',
    'interior'
]

df[categorical_columns] = df[categorical_columns].fillna('Unknown')

# Convert saledate to datetime

df['saledate'] = pd.to_datetime(
    df['saledate'],
    errors='coerce',
    utc=True
)

print(df['saledate'].dtype)

print("Missing saledate after conversion:")
print(df['saledate'].isnull().sum())

# Remove invalid saledate after conversion
df = df.dropna(subset=['saledate'])

#extract year and month from saledate
df['sale_year'] = df['saledate'].dt.year
df['sale_month'] = df['saledate'].dt.month

# Convert to integer
df['sale_year'] = df['sale_year'].astype(int)
df['sale_month'] = df['sale_month'].astype(int)

# Keep only realistic sale years
df = df[df['sale_year'].between(2014, 2015)]
print(sorted(df['sale_year'].unique()))

# Check result
print(df[['saledate', 'sale_year', 'sale_month']].head())


print("Rows after removing invalid dates:", len(df))
print("Missing saledate:", df['saledate'].isnull().sum())

# Check lowest selling prices
print(df.sort_values('sellingprice').head(10)[['make', 'model', 'year', 'sellingprice']])

print("Prices below 100:")
print((df['sellingprice'] < 100).sum())

# Remove unrealistic low selling prices
df = df[df['sellingprice'] >= 100]

print("Rows after removing low prices:", len(df))

print(df.sort_values('sellingprice').head())

print("Prices below 100:")
print((df['sellingprice'] < 100).sum())

#check outlier price
print(df.sort_values('sellingprice', ascending=False).head(10)[
    ['make','model','year','sellingprice']
])

print(df[df['sellingprice'] > 200000][
    ['make','model','year','sellingprice','odometer']
])

# Remove incorrect Ford Escape price outlier
df = df[~(
    (df['make'] == 'Ford') &
    (df['model'] == 'Escape') &
    (df['year'] == 2014) &
    (df['sellingprice'] == 230000)
)]

print("Rows after removing outlier:", len(df))

print(df.sort_values('sellingprice', ascending=False).head())

#final validation
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.dtypes)
print(df.shape)

#filled remaining missing values in 3 columns with median
df['odometer'] = df['odometer'].fillna(df['odometer'].median())
df['condition'] = df['condition'].fillna(df['condition'].median())
df['mmr'] = df['mmr'].fillna(df['mmr'].median())

print(df.isnull().sum())



#change state name to full
state_mapping = {
    'ab':'Alberta',
    'al':'Alabama',
    'az':'Arizona',
    'ca':'California',
    'co':'Colorado',
    'fl':'Florida',
    'ga':'Georgia',
    'hi':'Hawaii',
    'il':'Illinois',
    'in':'Indiana',
    'la':'Louisiana',
    'ma':'Massachusetts',
    'md':'Maryland',
    'mi':'Michigan',
    'mn':'Minnesota',
    'mo':'Missouri',
    'ms':'Mississippi',
    'nc':'North Carolina',
    'ne':'Nebraska',
    'nj':'New Jersey',
    'nm':'New Mexico',
    'ns':'Nova Scotia',
    'nv':'Nevada',
    'ny':'New York',
    'oh':'Ohio',
    'ok':'Oklahoma',
    'on':'Ontario',
    'or':'Oregon',
    'pa':'Pennsylvania',
    'pr':'Puerto Rico',
    'qc':'Quebec',
    'sc':'South Carolina',
    'tn':'Tennessee',
    'tx':'Texas',
    'ut':'Utah',
    'va':'Virginia',
    'wa':'Washington',
    'wi':'Wisconsin'
}

df['location_name'] = df['state'].map(state_mapping)

# Test reload clean data
clean_df = pd.read_csv("data/clean_car_prices.csv")

print(clean_df.shape)
print(clean_df.head())

print(df.columns)

text_columns = [
    'make',
    'model',
    'trim',
    'body',
    'transmission',
    'vin',
    'state',
    'color',
    'interior',
    'seller',
    'saledate_raw'
]

for col in text_columns:
    print(col, df[col].str.len().max())

print(df[['year','condition','odometer','mmr','sellingprice']].dtypes)


df.to_csv("data/clean_car_prices.csv", index=False)
print("Clean dataset saved successfully!")
