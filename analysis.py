import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("food_delivery_dataset.csv")

print(df.head())
print(df.info())
print(df.describe())

# Top cities by revenue
city_revenue = df.groupby("City")["Final_Amount"].sum().sort_values(ascending=False)
print(city_revenue)

# Popular food types
food_orders = df["Food_Type"].value_counts()
print(food_orders)

# Average delivery time by city
delivery = df.groupby("City")["Delivery_Time_Min"].mean().sort_values(ascending=False)
print(delivery)

# Visualizations
plt.figure(figsize=(10,5))
city_revenue.plot(kind="bar")
plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
food_orders.plot(kind="bar")
plt.title("Orders by Food Type")
plt.xlabel("Food Type")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Distance_KM", y="Delivery_Time_Min", hue="Order_Status")
plt.title("Distance vs Delivery Time")
plt.tight_layout()
plt.show()
