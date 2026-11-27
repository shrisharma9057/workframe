import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus("Monika@9664")

engine = create_engine(
    f"mysql+mysqlconnector://root:{password}@localhost/student_db"
)

query = "SELECT * FROM students"

df = pd.read_sql(query, engine)

print(df)
print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df["age"].value_counts())