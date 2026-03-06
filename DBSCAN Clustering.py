# loading the dataset

# importing the libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
dataset = pd.read_csv('seattle-weather.csv',nrows=500)

# printing first five rows of the dataset
print(dataset.head(5))

# printing the shape of dataset
print(dataset.shape)

# checking for any
# null values present
print(dataset.isnull().sum())
# extracting values from two
# columns for clustering
dataset.fillna(999, inplace=True)
dataset_new = dataset[['temp_max',
                       'temp_min']].values
# determining the maximum number of clusters
# using the simple method
limit = int((dataset_new.shape[0] // 2) ** 0.5)

# selecting optimal value of 'k'
# using elbow method

# wcss - within cluster sum of
# squared distances
wcss = {}

for k in range(2, limit + 1):
    model = KMeans(n_clusters=k)
    model.fit(dataset_new)
    wcss[k] = model.inertia_

# plotting the wcss values
# to find out the elbow value
plt.plot(wcss.keys(), wcss.values(), 'gs-')
plt.xlabel('Values of "k"')
plt.ylabel('WCSS')
plt.show()
# extracting values from two
# columns for clustering
dataset_new = dataset[['temp_max',
                       'temp_min']].values
# determining the maximum number of clusters
# using the simple method
limit = int((dataset_new.shape[0] // 2) ** 0.5)

# determining number of clusters
# using silhouette score method
for k in range(2, limit + 1):
    model = KMeans(n_clusters=k)
    model.fit(dataset_new)
    pred = model.predict(dataset_new)
    score = silhouette_score(dataset_new, pred)
    print('Silhouette Score for k = {}: {:<.3f}'.format(k, score))
# clustering the data using Kmeans
# using k = 5
model = KMeans(n_clusters=5)

# predicting the clusters
pred = model.fit_predict(dataset_new)

# plotting all the clusters
colours = ['red', 'blue', 'green', 'yellow', 'orange']

for i in np.unique(model.labels_):
    plt.scatter(dataset_new[pred == i, 0],
                dataset_new[pred == i, 1],
                c=colours[i])

# plotting the cluster centroids
plt.scatter(model.cluster_centers_[:, 0],
            model.cluster_centers_[:, 1],
            s=200,  # marker size
            c='black')

plt.title('K Means clustering')
plt.xlabel('year')
plt.ylabel('Production')
plt.show()