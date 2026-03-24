import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


conn = sqlite3.connect("sales.db")
df = pd.read_sql("""
SELECT Region, SUM(Revenue) as Total_Revenue
FROM sales_data
GROUP BY Region
""", conn)

print(df)
df.plot(x='Region', y='Total_Revenue', kind='bar')
plt.show()
conn.close()