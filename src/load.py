import os
import pandas as pd
from sqlalchemy import create_engine

password = os.environ["DB_PASSWORD"]
engine = create_engine(f"mysql+pymysql://root:{password}@localhost/weather_db")
df = pd.read_csv("data/clean_weather.csv")
df.to_sql("weather", engine, if_exists="replace", index=False)
print("loaded", len(df), "rows")