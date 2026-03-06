import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, TimeSeriesSplit
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
df = pd.read_csv('seattle-weather.csv')
print(df.head(10))

print(df.info())

print(df.isna().sum().to_frame())
#df['weather'].value_counts().plot.pie()
#plt.savefig('static/images/weather.jpg')
df['is_sunny'] = df['weather'].map(lambda x: 1 if x == 'sun' else 0)
#df['is_sunny'].value_counts().plot.pie()
#plt.savefig('static/images/is_sunny.jpg')
#extract datetime frame
df['date'] = pd.to_datetime(df['date'])
df_time = df[['date', 'is_sunny', 'weather']].copy()
df_time
df_time.iloc[-100:]['is_sunny'].plot()
df_time['day'] = df_time['date'].dt.day
df_time['month'] = df_time['date'].dt.month
df_time['year'] = df_time['date'].dt.year
df_time['day_of_week'] = df_time['date'].dt.dayofweek

df_time
sns.countplot(df_time, x='year', hue='is_sunny')
plt.savefig('static/images/yearis_sunny.jpg')
sns.countplot(df_time, x='month', hue='is_sunny')
plt.savefig('static/images/month_sunny.jpg')
sns.countplot(df_time, x='day_of_week', hue='is_sunny')
plt.savefig('static/images/day_of_week_sunny.jpg')
pd.plotting.autocorrelation_plot(df['is_sunny'])
df['lag_30'] = df['is_sunny'].shift(30)
df['lag_180'] = df['is_sunny'].shift(180)
df['lag_365'] = df['is_sunny'].shift(365)

sns.heatmap(df[['lag_30', 'lag_180', 'lag_365', 'is_sunny']].corr(), annot=True)
df['rolling_5'] = df['is_sunny'].rolling(35).sum()

plt.figure(figsize = (10, 2))
sns.countplot(df, x='rolling_5', hue='is_sunny')
plt.savefig('static/images/rolling_5.jpg')
plt.show()
y = df['is_sunny'][35:]
X = df.drop(['date', 'is_sunny', 'weather', 'lag_180', 'lag_365', 'precipitation', 'temp_max', 'temp_min', 'wind'], axis = 1)[35:]

X['dayofweek'] = df['date'].dt.dayofweek
X['day'] = df['date'].dt.day
X['month'] = df['date'].dt.month
X['year'] = df['date'].dt.year

X
tscv = TimeSeriesSplit(5)
acc_score = []
for i, (train_ind, test_ind) in enumerate(tscv.split(X)):
    X_train, y_train = X.iloc[train_ind], y.iloc[train_ind]
    X_test, y_test = X.iloc[test_ind], y.iloc[test_ind]

    model = LogisticRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    acc_score.append(acc)

    print(f'{i}th iter:')
    print(classification_report(y_test, y_pred))
tscv = TimeSeriesSplit(5)
acc_score = []
for i, (train_ind, test_ind) in enumerate(tscv.split(X)):
    X_train, y_train = X.iloc[train_ind], y.iloc[train_ind]
    X_test, y_test = X.iloc[test_ind], y.iloc[test_ind]

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    acc_score.append(acc)

    print(f'{i}th iter:')
    print(classification_report(y_test, y_pred))
num_cols = ['precipitation', 'temp_max', 'temp_min', 'wind']
for column in num_cols:
    sns.kdeplot(df, hue='is_sunny', x=column)
    plt.title(column)
    plt.savefig('static/images/'+column+'r5.jpg')

    plt.show()
sns.heatmap(df[num_cols].corr(), annot=True)
df['precipitation_rolling_5'] = df['precipitation'].rolling(5).sum()
sns.kdeplot(df, x = 'precipitation_rolling_5', hue = 'is_sunny')
plt.savefig('static/images/r4.jpg')
sns.scatterplot(df, x = 'precipitation_rolling_5', y='precipitation', hue='is_sunny')
plt.savefig('static/images/r_5.jpg')
sns.kdeplot(df, x=df['temp_max'].rolling(7).mean(), hue='is_sunny')
plt.savefig('static/images/temp_max.jpg')
sns.kdeplot(df, x=df['temp_min'].rolling(7).mean(), hue='is_sunny')
plt.savefig('static/images/ro5.jpg')
df['temp_max_roll_7'] = df['temp_max'].rolling(20).mean()
df['temp_min_roll_7'] = df['temp_min'].rolling(20).mean()

sns.scatterplot(df, x='temp_max_roll_7', y='temp_min_roll_7', hue='is_sunny')
plt.savefig('static/images/tem.jpg')
