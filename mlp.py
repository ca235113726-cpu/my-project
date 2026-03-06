# This Python 3 environment comes with many helpful analytics libraries installed
# It is defined by the kaggle/python Docker image: https://github.com/kaggle/docker-python
# For example, here's several helpful packages to load

import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)

# Input data files are available in the read-only "../input/" directory
# For example, running this (by clicking run or pressing Shift+Enter) will list all files under the input directory
import pickle
import os
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        print(os.path.join(dirname, filename))

# You can write up to 20GB to the current directory (/kaggle/working/) that gets preserved as output when you create a version using "Save & Run All"
# You can also write temporary files to /kaggle/temp/, but they won't be saved outside of the current session
import pandas as pd
import seaborn as sns

df = pd.read_csv('seattle-weather.csv')
df['date'] = pd.to_datetime(df['date']) #converts 'date' datatype to a date datatype
sns.pairplot(df, corner=True)
from sklearn.preprocessing import LabelEncoder

# Encode the season
season_map = {1:'Winter',
              2:'Winter',
              3:'Spring',
              4:'Spring',
              5:'Spring',
              6:'Summer',
              7:'Summer',
              8:'Summer',
              9:'Autumn',
              10:'Autumn',
              11:'Autumn',
              12:'Winter'
              }

df['season'] = df['date'].dt.month.map(season_map) # A 'season' feature that encodes the 'date' datatype into four seasons
df = pd.get_dummies(df, columns=['season']) # categorizes the season values into four new 'season' features
# Encode the weather label
le = LabelEncoder()
df['weather_label']=le.fit_transform(df['weather']) # creates a new feature that encodes the five weather strings into categorical values
df['temp_range'] = df['temp_max'] - df['temp_min'] # creates a new feature from the difference between max and min temperature
feature =['date', 'precipitation', 'temp_max', 'temp_min', 'wind']
feature.remove('date')
df['weather_label']
X = df[feature].values
y = df['weather_label'].values
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split

#Splitting X and y into training and testing Dataset
X_train, X_test, y_train, y_test = train_test_split(X,y, shuffle=True)
from sklearn.neural_network import MLPClassifier

mlp = MLPClassifier(max_iter=1000)
mlp.fit(X_train, y_train)

y_pred2 = mlp.predict(X_test)
filename = 'prediction-model.pkl'
pickle.dump(mlp, open(filename, 'wb'))
print('Score: ', mlp.score(X_test,y_test))

#Confusion_matrix for Neural_network
confu_mat2 = confusion_matrix(y_test, y_pred2)
disp = ConfusionMatrixDisplay(confu_mat2, display_labels=le.classes_)
disp.plot()

for class_number,count in enumerate(np.bincount(y_test)):
    print(le.classes_[class_number], " :", count)
plt.title("Neural_Network")
plt.show()
plt.savefig("Seattle_Con2.pdf")