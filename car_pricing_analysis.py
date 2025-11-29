# Import pandas library
import pandas as pd
import numpy as np

# Read the online file by the URL provides above, and assign it to variable "df"
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/auto.csv"
df = pd.read_csv(file_path, header=None)

# show the first 5 rows using dataframe.head() method
print("The first 5 rows of the dataframe") 
df.head()

# Check the bottom 10 rows of data frame "df"
df.tail(10)

# Add Headers manually
# First, we create a list "headers" that include all column names in order. Then, we use dataframe.columns = headers to replace the headers with the list we created.First, we create a list "headers" that include all column names in order. Then, we use dataframe.columns = headers to replace the headers with the list we created.
# create headers list
headers = ["symboling","normalized-losses","make","fuel-type","aspiration", "num-of-doors","body-style",
         "drive-wheels","engine-location","wheel-base", "length","width","height","curb-weight","engine-type",
         "num-of-cylinders", "engine-size","fuel-system","bore","stroke","compression-ratio","horsepower",
         "peak-rpm","city-mpg","highway-mpg","price"]
print("headers\n", headers)

df.columns = headers
df.head(10)
df.dtypes
df.describe()
df.info()

# We need to replace the "?" symbol with NaN so the dropna() can remove the missing values:
df1=df.replace('?',np.nan)
df2 =df1.replace(' ',np.nan)
df3 =df2.replace('Null',np.nan)
df3.head(10)

# We can drop missing values along the column "price" as follows:
df=df3.dropna(subset=["price"], axis=0)
df.head(20)
print(df.columns)



