import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns

# data access 
df= pd.read_csv('customer_shopping_behavior.csv',encoding='latin1')

# top \ bottom 10 
print(df.head())
print(df.tail())

# data 
print('data info -->>>')
print(df.info())
print('descriptive statics of numrical column ')
print(df.describe())
print('sum of nulls')
print(df.isnull().sum())

# taking meadian by grouping the category to repalce missig values
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x:x.fillna(x.median()))
print('\n\n\nafter replacing null values \n\n')
print(df.isnull().sum())

'''now we change the column names into snakecase
so the data consistancy will maintain
and no error will comeup  '''
df.columns= df.columns.str.lower()
# now we replace the empty space with _ 
print(df.columns )

df.columns=df.columns.str.replace(' ','_')
print('\n')
print(df.columns)

# renaming the 'purchase_amount_(usd)' column to simple 
df=df.rename(columns={'purchase_amount_(usd)' : 'purchase_amount'})

# *****now performing feature engineering stuff*****

# creating age groups 
# useful in marketing and understanding customer behavior
print(df['age'].agg([min, max])) # 18-70
label=['young_adult','adult','middle_aged','senior_citizen'] 
# using these labels we split our ages into 4 equal groups 
df['age_group']=pd.qcut(df['age'] , q=4 , labels=label) # this will make the age groups 

# now positioning the grouped_age with age 
col=df.pop("age_group")
df.insert(2,"age_group",col)
print('after positioning')


# create column purchase frequency days 
frequency_maping ={
    'Fortnightly':14,
    'Weekly':7,
    'Monthly':30,
    'Quarterly':90,
    'Bi-Weekly':14,
    'Annually':365,
    'Every 3 Months':90
}

# creting numeric column for frequency days 
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_maping)

# now we have promo_code and discount column we need to check do they both same 
# if yes we will drop one of them 
print((df['discount_applied'] == df['promo_code_used']).all())
# yes they both same we drop the promo_code_used column 
df=df.drop('promo_code_used',axis=1)
print(df.columns)

'''now our data is ready to import into 
postgressql for further analysis and visualization '''
from sqlalchemy import create_engine

# PostgreSQL connection details
username = "postgres"
password = "sahil123"
host = "localhost"
port = "5432"
database = "CUSTOMER_BEHAVIOR_1"

# Create PostgreSQL engine
engine = create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

# Save DataFrame to PostgreSQL
df.to_sql(
    name="customer",
    con=engine,
    if_exists="replace",
    index=False
)

print(" Data successfully saved to PostgreSQL")
