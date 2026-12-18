# import pandas as pd
import pandas as pd

# Load dataset
df = pd.read_csv("data/car_prices.csv")

# Tengok 5 data pertama
print(df.head())

# Tengok jumlah row dan column
print(df.shape)

# Tengok nama column
print(df.columns)

# Check missing values
print(df.isnull().sum())

# Check data types
print(df.dtypes)

# Check duplicate rows
print(df.duplicated().sum())

print(df.describe())

#data validation
print(df[['make', 'model', 'year', 'sellingprice']].sort_values('sellingprice').head(10))
print(df[['make', 'model', 'year', 'sellingprice']].sort_values('sellingprice', ascending=False).head(10))

#berapa banyak harga bawah 100
print(df[df['sellingprice'] < 100].shape)

#fordescape kena check sebab harga jadi mahal
print(df[df['sellingprice'] == 230000][['make','model','year','sellingprice']])
