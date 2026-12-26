import numpy as np
import pandas as pd

df = pd.read_csv("blinkit.csv")

df

df.head(2)
df.head(90)
df.head(-8000)

df.tail(4)
df.tail(-6)

df.columns
df.columns[0]
df.columns[1][5]

df.describe()

df.info()
