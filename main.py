#python libraries --1.pandas 2.numpy 3.matplotlib
#sales data analysis
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data=pd.read_csv("sales_dataset.csv")
#checking the data
# print(data)
#csv to DataFrame
df=pd.DataFrame(data)
# print(type(data))
#explore the dataset
#fist 5 rows
# print(df.head())
#last 5 rows
# print(df.tail())
#dataset clear info
# print(df.info())
#total records and columns
#print(df.shape)
#Dataset columns
# print('Dataset columns',df.columns)
#all datatpes in dataset
#print(df.dtypes)
#statistical summary
# print(df.describe())
#to check null values in  the dataset
# print(df.isnull().sum())
#to check duplicate values
# print(df.duplicated().sum())
#to remove duplicate data
# print(df.drop_duplicates())
#convert series data to numpy
sales=df["Total_Sales"].to_numpy()
quantity=df["Quantity"].to_numpy()
# Agg fuctions using with numpy
# print("Total_Sales:",np.sum(sales))
# print("minimum sales:",np.min(sales))
# print("miximum sales:",np.max(sales))
# print("average sales:",np.mean(sales))
# print("median sales:",np.median(sales))

# print("Total Quantity:",np.sum(quantity))
# print("minimum Quantity:",np.min(quantity))
# print("maximum Quantity:",np.max(quantity))
# print("average Quantity:",np.mean(quantity))

#total revenue for each quantity
total_quantity=df.groupby("Category")["Total_Sales"].sum()
# print(total_quantity)
total_quantity=total_quantity.sort_values(ascending=False)
# print(total_quantity)
# total_quantity.plot(kind='bar',
#                 color='green')
# plt.title("category-wise sales")
# plt.xlabel("category")
# plt.ylabel("Total_sales")
# plt.show()

# regional_sales=df.groupby("Unit_Price")["Total_Sales"].sum()
# regional_sales=regional_sales.sort_values(ascending=False)
# print(regional_sales)
# regional_sales.plot(kind="bar",
#                     color="brown")
# plt.title("Region-wise sales")
# plt.xlabel("Region")
# plt.ylabel("Toatl sales") 
# plt.show()                  



























