import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("COVID-19-global-data.csv.xls")

df.columns = df.columns.str.strip()   # ✅ fix
df['Date_reported'] = pd.to_datetime(df['Date_reported'])

#print(df.head())

# Top 10 countries by deaths
top_deaths = df.groupby('Country')['Deaths'].sum().sort_values(ascending=False).head(10)

top_deaths.plot(kind='bar')
plt.savefig("top10_deaths.png")
plt.show()


# India day-wise cases
india = df[df['Country'] == 'India']

india_cases = india.groupby('Date_reported')['Cases'].sum()

india_cases.plot(kind='line')
plt.title("Day-wise COVID Cases in India")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.savefig("india_cases.png")
plt.show()
plt.show()





# Cases and Deaths by Region
region_data = df.groupby('Region')[['Cases', 'Deaths']].sum()

region_data.plot(kind='line')
plt.title("Cases and Deaths by Region")
plt.xlabel("Region")
plt.ylabel("Count")
plt.savefig("region_cases.png")
plt.show()


# 4 Countries comparison
countries = ['India', 'United States of America', 'Brazil', 'Russian Federation']

df_4 = df[df['Country'].isin(countries)]

df_4_grouped = df_4.groupby(['Date_reported', 'Country'])['Cases'].sum().unstack()

df_4_grouped.plot()
plt.title("India vs USA vs Brazil vs Russia")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.savefig("4_country_comparison.png")
plt.show()




# Top 5 countries by cases (Pie Chart)
top_cases = df.groupby('Country')['Cases'].sum().sort_values(ascending=False).head(5)

top_cases.plot(kind='pie', autopct='%1.1f%%')
plt.title("Top 5 Countries by Cases")
plt.ylabel("")
plt.savefig("top5_pie.png")
plt.show()



plt.show()