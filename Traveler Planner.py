import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Weather Dataset.csv')

data.head(5)

data.info()

data.isnull().sum()

mean_temp = np.mean(data['Temperature (C)'])
print("Mean Temperature (C):", mean_temp)

var_temp = np.var(data['Temperature (C)'])
print("Variance of Temperature (C):", var_temp)

standard_dev_temp = np.std(data['Temperature (C)'])
print("Standard Deviation of Temperature (C):", standard_dev_temp)

for i in range(1, 13):
    month = data.loc[data['month'] == i]['Temperature (C)']
    print("For Month" + str(i))
    print("Mean Temperature (C):"+ str(np.mean(month)))
    print("Standard Deviation of Temperature (C):"+ str(np.std(month))+ "\n")