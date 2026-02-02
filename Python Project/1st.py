# Using the Pandas library, load a CSV file and perform basic data analysis tasks, such as
# calculating the average of a selected column. Additionally, use Matplotlib to create
# visualizations, including bar charts, scatter plots, and heatmaps, to analyze the data. Provide
# insights and observations based on the analysis and visualizations.


import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("data.csv")

print("Data Loaded Successfully")
print(df)

# Average Salary
avg_salary = df["Salary"].mean()
print("Average Salary =", avg_salary)

# -------- BAR CHART --------
plt.bar(df["Name"], df["Salary"])
plt.xlabel("Name")
plt.ylabel("Salary")
plt.title("Salary by Name")
plt.show()

# -------- SCATTER PLOT --------
plt.scatter(df["Experience"], df["Salary"])
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Experience vs Salary")
plt.show()

# -------- HEATMAP (without seaborn) --------
corr = df[["Age", "Salary", "Experience"]].corr()

plt.imshow(corr)
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()
