import pandas as pd
import matplotlib.pyplot as plt #plot temperature graph
import seaborn as sns #Rainfall Visulaization 
d=pd.read_excel("C:\\Users\\vyshu\\OneDrive\\Desktop\\Weather Data Analysis.xlsx")
df=pd.DataFrame(d)
print(df)
print(df.head(10)) #10 rows 0f records
print(df.describe())
plt.plot(df['TEMPERATURE'])
plt.title("Temperature Analysis")
plt.xlabel("Dates")
plt.ylabel("Temperature")
plt.show()
sns.barplot(df['RAINFALL'])
plt.show()
df.corr()
sns.heatmap(df.corr(),annot=True,cmap="YlGnBu")
plt.show()