import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

df=pd.read_csv("movies_metadata.csv")
df.head()
df.info()

df.columns
df.describe()

df.shape

df.isnull().sum()






