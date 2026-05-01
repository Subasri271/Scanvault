import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "daily_sales":[30,15,10,2,8,20],
    "current_stock":[40,20,35,10,25,60]
}

df = pd.DataFrame(data)

df["days_left"] = df["current_stock"] / df["daily_sales"]

X = df[["daily_sales","current_stock"]]
y = df["days_left"]

model = LinearRegression()
model.fit(X,y)

prediction = model.predict([[30,40]])

print("Predicted days left:", prediction)