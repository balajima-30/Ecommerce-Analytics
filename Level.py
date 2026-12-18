import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Topic 1: Opening Multiple Sheets
#Task 1: List All Excel Sheets
#Open the Excel file 'Ecommerce_Analytics_Intermediate_Project.xlsx' and print the names of all the sheets inside it.
print('\nTask 1: List All Excel Sheets:')
file=pd.ExcelFile('Ecommerce_Analytics_Intermediate_Project.xlsx')
print(file.sheet_names)

#Task 2: Load the Orders Sheet
#Load the 'Raw_Orders' sheet into a DataFrame called 'df_orders' and check how many rows and columns it has.
print('\nTask 2: Load the Orders Sheet:')
df_orders = pd.read_excel(file, sheet_name='Raw_Orders')
print("Rows and columns:", df_orders.shape)

#Task 3: Load Customers and Products
#Load the 'Customers' sheet into 'df_customers' and the 'Products' sheet into 'df_products'.
print('\nTask 3: Load Customers and Products:')
df_customers=pd.read_excel(file,sheet_name='Customers')
df_products=pd.read_excel(file,sheet_name='Products')
print(df_customers)
print(df_products)

#Topic 2: Combining and Merging Tables
#Task 4: Combine Orders and Customers
#Merge 'df_orders' with 'df_customers' using the common 'Customer_ID' column so that customer details are added to each order.
print('\nTask 4: Combine Orders and Customers:')
df_merged = pd.merge(df_orders, df_customers, on='Customer_ID', how='left')
print(df_merged)

#Task 5: Add Product Details
#Merge the combined table with 'df_products' using 'Product_ID' to bring in product names, categories, and prices.
print('\nTask 5: Add Product Details:')
df_merged = pd.merge(df_merged, df_products, on='Product_ID', how='left')
print(df_merged)

#Task 6: Check Merged Table Rows
#Check the total number of rows in your newly merged table and verify that no order rows were lost during the merge.
print('\nTask 6: Check Merged Table Rows:')
print("Rows in df_orders:", len(df_orders))
print("Rows in df_merged:", len(df_merged))
print("No rows lost:", len(df_orders) == len(df_merged))

#Task 7: Find Missing Information
#Check if any orders have missing customer details or missing product information after merging.
print('\nTask 7: Find Missing Information:')
print(df_merged.isnull().sum())

#Topic 3: Working with Dates
#Task 8: Convert Columns to Proper Dates
#Convert 'Order_Date' and 'Delivery_Date' into proper datetime format so Python understands them as real dates.
print('\nTask 8: Convert Columns to Proper Dates:')
df_merged['Order_Date'] = pd.to_datetime(df_merged['Order_Date'])
df_merged['Delivery_Date'] = pd.to_datetime(df_merged['Delivery_Date'])
print(df_merged[['Order_Date', 'Delivery_Date']].dtypes)

#Task 9: Extract Year and Month
#Create new columns for 'Order_Year', 'Order_Month_Number', and 'Order_Month_Name' by extracting them from 'Order_Date'.
print('\nTask 9: Extract Year and Month:')
df_merged['Order_Year'] = df_merged['Order_Date'].dt.year
df_merged['Order_Month_Number'] = df_merged['Order_Date'].dt.month
df_merged['Order_Month_Name'] = df_merged['Order_Date'].dt.month_name()
print(df_merged[['Order_Date', 'Order_Year', 'Order_Month_Number', 'Order_Month_Name']].head())

#Task 10: Extract Day of the Week
#Create a column for the day of the week name (like Monday, Tuesday) to find out which days customers order most.
print('\nTask 10: Extract Day of the Week:')
df_merged['Order_Day'] = df_merged['Order_Date'].dt.day_name()
print(df_merged['Order_Day'].value_counts())

#Topic 4: Delivery and Shipping Analysis
#Task 11: Calculate Delivery Days
#Create a new column called 'Delivery_Days' by subtracting 'Order_Date' from 'Delivery_Date' to see how long delivery took.
print('\nTask 11: Calculate Delivery Days:')
df_merged['Delivery_Days'] = (df_merged['Delivery_Date'] - df_merged['Order_Date']).dt.days
print(df_merged[['Order_Date', 'Delivery_Date', 'Delivery_Days']].head())

#Task 12: Handle Cancelled Orders
#Check for orders where delivery date is empty (cancelled orders) and ensure their delivery days do not cause errors.
print('\nTask 12: Handle Cancelled Orders:')
cancelled = df_merged[df_merged['Delivery_Date'].isnull()]
print("Orders with empty delivery date:", len(cancelled))
print(cancelled[['Order_ID', 'Order_Status', 'Delivery_Date', 'Delivery_Days']])

#Task 13: Calculate Average Delivery Time
#Find the overall average number of days it takes for orders to be successfully delivered.
print('\nTask 13: Calculate Average Delivery Time:')
delivered = df_merged[df_merged['Order_Status'] == 'Delivered']
print("Average delivery days:", round(delivered['Delivery_Days'].mean(), 2))

#Task 14: Delivery Speed by Membership Tier
#Find the average delivery days for Gold, Silver, and Bronze members to see who gets deliveries faster.
print('\nTask 14: Delivery Speed by Membership Tier:')
print(delivered.groupby('Membership_Tier')['Delivery_Days'].mean().round(2))

#Task 15: Filter First Quarter Orders
#Filter and display all orders that were placed between January and March (Quarter 1).
print('\nTask 15: Filter First Quarter Orders:')
q1_orders = df_merged[df_merged['Order_Month_Number'] <= 3]
print("Q1 orders:", len(q1_orders))
print(q1_orders)

#Topic 5: Cleaning Text Columns
#Task 16: Clean Customer and City Names
#Convert all text in 'Customer_Name' and 'City' to UPPERCASE and remove any accidental blank spaces at the start or end.
print('\nTask 16: Clean Customer and City Names:')
df_merged['Customer_Name'] = df_merged['Customer_Name'].str.strip().str.upper()
df_merged['City'] = df_merged['City'].str.strip().str.upper()
print(df_merged[['Customer_Name', 'City']].head())

#Task 17: Find Audio and Tech Products
#Find and display all orders where the product name contains keywords like 'Headphones' or 'Keyboard'.
print('\nTask 17: Find Audio and Tech Products:')
tech = df_merged[df_merged['Product_Name'].str.contains('Headphone or Keyboard',na=False)]
print(tech[['Order_ID','Product_Name']])

#Task 18: Clean Product Codes
#Remove the text prefix 'SKU-' from the 'Product_ID' column so that only the number remains.
print('\nTask 18: Clean Product Codes:')
df_merged['Product_ID'] = df_merged['Product_ID'].str.replace('SKU-','')
print(df_merged['Product_ID'].head())

#Task 19: Check Name Lengths
#Calculate and display the number of letters in each customer's name.
print('\nTask 19: Check Name Lengths:')
df_merged['Name_Length'] = df_merged['Customer_Name'].str.len()
print(df_merged[['Customer_Name','Name_Length']].head())

#Task 20: Filter by Order Number Pattern
#Find and display all orders whose order number ends with the number '0'.
print('\nTask 20: Filter by Order Number Pattern:')
ends_zero = df_merged[df_merged['Order_ID'].str.endswith('0')]
print(ends_zero[['Order_ID']])

#Task 21: Count Word Appearances
#Count how many times the word 'Smart' appears in the product names list.
print('\nTask 21: Count Word Appearances:')
print("Smart appears:",df_merged['Product_Name'].str.contains('Smart').sum())

#Topic 6: Grouping and Calculating Totals
#Task 22: Sales Summary by Membership Tier
#Group the data by 'Membership_Tier' and calculate total sales, average order value, and total order count for each tier.
print('\nTask 22: Sales Summary by Membership Tier:')
tier_summary = df_merged.groupby('Membership_Tier')['Final_Amount'].agg(['sum','mean','count'])
print(tier_summary)

#Task 23: Sales by City and Category
#Group the data by both 'City' and 'Category' to find total sales and average customer rating for each combination.
print('\nTask 23: Sales by City and Category:')
print(df_merged.groupby(['City', 'Category']).agg({'Final_Amount': 'sum', 'Customer_Rating': 'mean'}))

#Task 24: Create a City vs Category Pivot Table
#Create a summary table showing total sales with 'City' as rows and 'Category' as columns.
print('\nTask 24: Create a City vs Category Pivot Table:')
pivot = df_merged.pivot_table(values='Final_Amount',index='City',columns='Category',aggfunc='sum')
print(pivot)

#Task 25: Split and Stack Data
#Split your dataset into two halves (first 400 rows and remaining rows), and then join them back together row by row.
print('\nTask 25: Split and Stack Data:')
part1 = df_merged.iloc[:400]
part2 = df_merged.iloc[400:]
joined = pd.concat([part1, part2])
print("Part 1:",len(part1),"Part 2:",len(part2),"Joined:",len(joined))

#Topic 7: Ranking and Comparisons
#Task 26: Rank Highest Orders in Each Category
#Create a column that ranks orders from highest to lowest sales amount within each product category.
print('\nTask 26: Rank Highest Orders in Each Category:')
df_merged['Rank'] = df_merged.groupby('Category')['Final_Amount'].rank(ascending=False)
print(df_merged.sort_values(['Category', 'Rank'])[['Category', 'Order_ID', 'Final_Amount', 'Rank']].head(10))

#Task 27: Find Top 3 Customers by Tier
#Find and display the top 3 highest spending individual customers in Gold, Silver, and Bronze tiers.
print('\nTask 27: Find Top 3 Customers by Tier:')
spend = df_merged.groupby(['Membership_Tier', 'Customer_ID'])['Final_Amount'].sum().reset_index()
top3 = spend.sort_values('Final_Amount', ascending=False).groupby('Membership_Tier').head(3)
print(top3.sort_values(['Membership_Tier', 'Final_Amount'], ascending=[True, False]))

#Task 28: Check Discount vs Quantity
#Calculate the correlation value between 'Discount_Rate' and 'Quantity' to see if higher discounts make people buy more.
print('\nTask 28: Check Discount vs Quantity:')
print("Correlation:",round(df_merged['Discount_Rate'].corr(df_merged['Quantity']),3))

#Topic 8: Visualizing Results with Charts
#Task 29: Line Chart of Monthly Sales by Tier
#Create a line chart showing monthly sales trends with separate colored lines for Gold, Silver, and Bronze members.
print('\nTask 29: Line Chart of Monthly Sales by Tier:')
df_merged['Month'] = df_merged['Order_Date'].dt.to_period('M').astype(str)
monthly_sales = df_merged.pivot_table(values='Final_Amount', index='Month', columns='Membership_Tier', aggfunc='sum')
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Sales by Membership Tier')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.show()

#Task 30: Box Plot of Delivery Days
#Create a box plot showing the spread and median of delivery days across different order statuses.
print('\nTask 30: Box Plot of Delivery Days:')
sns.boxplot(x='Order_Status', y='Delivery_Days', data=df_merged)
plt.title('Delivery Days by Order Status')
plt.show()

#Task 31: Scatter Plot of Price vs Final Amount
#Create a scatter plot comparing 'List_Price' and 'Final_Amount', coloring the dots by product category.
print('\nTask 31: Scatter Plot of Price vs Final Amount:')
sns.scatterplot(x='List_Price', y='Final_Amount', hue='Category', data=df_merged)
plt.title('List Price vs Final Amount')
plt.show()

#Task 32: Correlation Heatmap
#Create a color-coded heatmap showing relationships between price, discount rate, quantity, and rating.
print('\nTask 32: Correlation Heatmap:')
corr = df_merged[['List_Price', 'Discount_Rate', 'Quantity', 'Customer_Rating']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()

#Task 33: Two-in-One Sales and Rating Chart
#Create a chart showing monthly total revenue as bars and average customer rating as a line on the same graph.
print('\nTask 33: Two-in-One Sales and Rating Chart:')
revenue = df_merged.groupby('Month')['Final_Amount'].sum()
rating = df_merged.groupby('Month')['Customer_Rating'].mean()
revenue.plot(kind='bar', color='skyblue')
plt.ylabel('Total Revenue')
plt.twinx()
plt.plot(rating.values, color='red', marker='o')
plt.ylabel('Average Rating')
plt.title('Monthly Revenue and Average Rating')
plt.show()

#Task 34: Side-by-Side Dashboard Charts
#Create a 2-chart layout showing total sales by city on the left and a histogram of customer ratings on the right.
print('\nTask 34: Side-by-Side Dashboard Charts:')
plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
df_merged.groupby('City')['Final_Amount'].sum().plot(kind='bar')
plt.title('Total Sales by City')
plt.subplot(1, 2, 2)
plt.hist(df_merged['Customer_Rating'], bins=5)
plt.title('Customer Ratings')
plt.show()

#Task 35: Save Your Final Cleaned Work
#Save your final merged and cleaned data into both an Excel file with multiple sheets and a CSV file.
print('\nTask 35: Save Your Final Cleaned Work:')
df_merged.to_csv('Final_Data.csv', index=False)
writer = pd.ExcelWriter('Final_Data.xlsx')
df_merged.to_excel(writer, sheet_name='Cleaned_Data', index=False)
tier_summary.to_excel(writer, sheet_name='Tier_Summary')
pivot.to_excel(writer, sheet_name='City_Category_Pivot')
writer.close()
print("Files saved")