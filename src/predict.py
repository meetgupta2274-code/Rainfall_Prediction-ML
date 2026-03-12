import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("models/rainfall_model.pkl", "rb"))

# Input data (must match training feature names exactly)
input_data = pd.DataFrame({
    "day":[1],
    "pressure":[1025],
    "maxtemp":[30],
    "temparature":[28],   # spelling must match dataset
    "mintemp":[24],
    "dewpoint":[20],
    "humidity":[70],
    "cloud":[60],
    "sunshine":[5],
    "winddirection":[90],
    "windspeed":[20]
})

prediction = model.predict(input_data)

if prediction[0] == 1:
    print("Rainfall Expected")
else:
    print("No Rainfall")