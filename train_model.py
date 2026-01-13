import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pickle

df = pd.read_csv("calories.csv")

X = df[['Age','Weight','Height','Duration','Heart_Rate']]
y = df['Calories']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

pickle.dump(model, open("calorie_model.pkl", "wb"))
print("✅ Model trained & saved")
