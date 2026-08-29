import pandas as pd
import matplotlib.pyplot as plt

'''
Level 1
How many Movies and TV Shows are in the dataset?
Create a bar chart comparing Movies and TV Shows.
Create a pie chart showing the percentage of Movies and TV Shows.
Create a histogram showing the distribution of release_year.
Which release year has the most titles?

Level 2
Find the top 5 countries with the most Netflix titles and visualize them using a bar chart.
Create a pie chart showing the distribution of the top 5 countries.
Create a histogram for movie durations.
Create a scatter plot comparing release_year and movie duration.
Create a bar chart showing the number of titles for each rating.

Level 3 — Subplots
Create 2 subplots: Movies vs TV Shows bar chart + release year histogram.
Create 2 subplots: Top 10 countries bar chart + ratings bar chart.
Create a 2×2 subplot containing a bar chart, pie chart, histogram, and scatter plot.
Give every subplot its own title.
Save your complete 2×2 analysis as netflix_analysis.png.
'''


data = pd.read_csv("netflix_practice_dataset.csv")
print(data.info())
print(data.columns)
print(data.isnull().sum())
print(data.shape)
print(data.head())

# Lvl-1
#1.
print(data["type"].value_counts())

#2
a  = len(data[data["type"]=="Movie"])
b = len(data[data["type"]=="TV Show"])
plt.bar(["Movie","TV Show"],[a,b],color="purple",edgecolor="white")
plt.show()

#3
plt.pie([a,b],autopct="%1.1f%%",labels=["Movie","TV Show"])
plt.show()

#4
c = data["release_year"]
plt.hist(c,color="orange",edgecolor="yellow")
plt.show()

#5
print(data.groupby("release_year")["title"].count().idxmax()) #idmax() tells the maximum index.

#LVL-2
#6
top = data.groupby("country")["title"].count()
top_1 = top.sort_values(ascending=False)
print(top_1.head())
plt.bar(top_1.head().index,top_1.head().values,color="Blue",edgecolor="green")
plt.show()

#7
plt.pie(top_1.head().values,labels=top_1.head().index,autopct="%1.1f%%")
plt.show()

#8
def ext (txt):
    a=""
    for i in txt:
        if i.isdigit()==True:
            a=a+i
        else:
            continue
    a=int(a)
    return(a)
            

time= data[data["type"]=="Movie"]["duration"].apply(ext)
plt.hist(time,color="black",edgecolor="white")
plt.show()

#9
plt.scatter(data[data["type"]=="Movie"]["release_year"],time,color="#000080")
plt.show()

#10
rating = data.groupby("rating")["title"].count()
plt.bar(rating.index,rating.values,color="gold",edgecolor="silver")
plt.show()

#LVL-3
#11
fig,ax=  plt.subplots(1,2)
ax[0].bar(data["type"].value_counts().index,data["type"].value_counts().values)
ax[1].hist(data["release_year"])
plt.show()

#12
'''Now its easy do it by yourself'''

plt.savefig("netflix_analysis.jpg",dpi=300,bbox_inches="tight")
