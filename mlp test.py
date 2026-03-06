# Importing essential libraries
import numpy as np
import pandas as pd
import pickle




filename = 'prediction-model.pkl'
classifier = pickle.load(open(filename, 'rb'))


data = np.array([[1230,15,69,140]])
my_prediction = classifier.predict(data)
print(my_prediction)
print(my_prediction[0])
ot=my_prediction[0]
print(ot)
if (ot == 0):
    r = "Drizzle"
    print("Drizzle")
elif (ot == 1):
    r = "Fog"
    print("Fog")
elif (ot == 2):
    r = "Rain"
    print("Rain")
elif (ot == 3):
    r = "snow"
    print("snow")
else:
    print("Sun")





