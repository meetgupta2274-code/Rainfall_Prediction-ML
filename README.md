# 🌧️ Rainfall Prediction using Machine Learning

This project builds a **Machine Learning model that predicts whether rainfall will occur based on weather conditions**.

The system analyzes meteorological parameters such as **temperature, humidity, pressure, cloud cover, and wind speed** to predict rainfall.

The model is trained using a **Random Forest Classifier** and deployed with a **Streamlit web application** for interactive predictions.

---

# 📊 Dataset

The dataset contains daily weather observations used to predict rainfall.

### Dataset Information

| Attribute       | Value              |
| --------------- | ------------------ |
| Dataset File    | `Rainfall.csv`     |
| Total Records   | 366                |
| Features        | Weather parameters |
| Target Variable | Rainfall (Yes/No)  |

### Input Features

| Feature       | Description           |
| ------------- | --------------------- |
| day           | Day of observation    |
| pressure      | Atmospheric pressure  |
| maxtemp       | Maximum temperature   |
| temparature   | Average temperature   |
| mintemp       | Minimum temperature   |
| dewpoint      | Dew point temperature |
| humidity      | Relative humidity     |
| cloud         | Cloud cover           |
| sunshine      | Sunshine hours        |
| winddirection | Wind direction        |
| windspeed     | Wind speed            |

### Target Variable

| Value | Meaning           |
| ----- | ----------------- |
| 1     | Rainfall Expected |
| 0     | No Rainfall       |

---

# 🧠 Machine Learning Model

The classification model used in this project is:

**Random Forest Classifier**

Random Forest is an ensemble learning algorithm that builds multiple decision trees and combines their predictions to improve accuracy and robustness.

### Model Performance

| Metric         | Value |
| -------------- | ----- |
| Model Accuracy | ~74%  |

---

# ⚙️ Technologies Used

The project is implemented using the following technologies:

* Python
* NumPy
* Pandas
* Scikit-Learn
* Streamlit
* Pickle (Model Serialization)

---

# 📁 Project Structure

```
Rainfall_Prediction-ML
│
├── dataset
│   └── Rainfall.csv
│
├── models
│   └── rainfall_model.pkl
│
├── src
│   ├── train_model.py
│   ├── predict.py
│   └── app.py
│
├── notebook
│   └── Rainfall_Prediction_ML.ipynb
│
├── screenshots
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# 🚀 How to Run the Project

### 1️⃣ Clone the repository

```
git clone https://github.com/meetgupta2274-code/Rainfall_Prediction-ML.git

cd rainfall-prediction-ml
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv myenv
```

Activate environment

Windows

```
myenv\Scripts\activate
```

Mac/Linux

```
source myenv/bin/activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Train the Model

```
python src/train_model.py
```

This will create the trained model file:

```
models/rainfall_model.pkl
```

---

### 5️⃣ Run Prediction Script

```
python src/predict.py
```

---

### 6️⃣ Run the Web Application

```
streamlit run src/app.py
```

The application will start at:

```
http://localhost:8501
```

---

# 🖥️ Web Application

The **Streamlit web application** allows users to input weather parameters and instantly predict whether rainfall is expected.

Users can enter:

* Temperature
* Humidity
* Pressure
* Wind Speed
* Cloud Cover
* Sunshine Hours

The model then predicts whether rainfall is likely to occur.

---

# 📈 Future Improvements

Possible improvements for this project include:

* Hyperparameter tuning for improved accuracy
* Adding additional weather datasets
* Deploying the model on cloud platforms
* Integrating real-time weather APIs

---

# 👨‍💻 Author

**Meet Gupta**

B.Tech Artificial Intelligence & Machine Learning
Honors in Data Science
