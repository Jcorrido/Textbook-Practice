import pandas as pd

hour=pd.read_csv('hour.csv')

# summary statistics
print(hour.head())
print('mean: ' + str(hour['count'].mean()))
print('median: ' + str(hour['count'].median()))
print('Standard deviation: ' + str(hour['count'].std()))
print('min: ' + str(hour['registered'].min()))
print('max: ' + str(hour['registered'].max()))
print(hour.describe())

# Analyzing Subsets of Data
print('value at row 4 column count' + str(hour.loc[3,'count']))
print('values at rows 3 to 5 in column registered' + str(hour.loc[2:4, 'registered']))
print('values from midnight to 4am: ' + str(hour.loc[hour['hr']>5, 'registered']))
print('the mean of values from midnight to 4am and where temp is less than .5: ' + str(hour.loc[(hour['hr']>5) & (hour['temp']<.50), 'count'].mean()))
print('the mean of values from midnight to 4am and where temp is greater than .5: ' + str(hour.loc[(hour['hr']>5) & (hour['temp']>.50), 'count'].mean()))
print('Group by count column by season')
print(hour.groupby(['season']).describe())

# Visualizing Data with Matplotlib
import matplotlib.pyplot as plt
hour_first48=hour.loc[0:48, :]
fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(x = hour_first48['instant'], y = hour_first48['count'], c='red', marker='+')
plt.xlabel("Hour")
plt.ylabel("Count")
plt.title("Ridership Count by Hour")

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(hour_first48['instant'], hour_first48['casual'], c='red', label='casual', linestyle='-')
ax.plot(hour_first48['instant'], hour_first48['registered'], c='blue', label='registered', linestyle='--')
ax.legend()

import seaborn as sns
fig, ax = plt.subplots(figsize=(10,6))
sns.boxplot(x='hr', y='registered', data=hour)
plt.xlabel("Hour")
plt.ylabel("Count")
plt.title("Counts by Hour")

fig, ax = plt.subplots(figsize=(10,6))
ax.hist(hour['count'], bins=80)
plt.xlabel("Ridership")
plt.ylabel("Frequency")
plt.title("Ridership Histogram")

thevariables = ['hr','temp', 'windspeed']
hour_first100=hour.loc[0:100, thevariables]
sns.pairplot(hour_first100, corner=True)
plt.show()

# Exploring Correlations
print(hour['casual'].corr(hour['registered']))
print(hour['temp'].corr(hour['hum']))

thenames=['hr','temp','windspeed']
cor_matrix = hour[thenames].corr()
print(cor_matrix)

plt.figure(figsize=(14,10))
sns.heatmap(cor_matrix, annot=True,cmap='binary',fmt=".3f", xticklabels=thenames, yticklabels=thenames)

df_hm=hour.pivot_table(index='hr',columns='weekday',values='count')
plt.figure(figsize=(20,10))
sns.heatmap(df_hm,fmt="d",cmap="binary",linewidths=.5,vmin=0)
plt.show()