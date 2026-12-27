import seaborn as sns
import pandas as pd
import os
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore", category=FutureWarning) 


#print(sns.get_dataset_names())

tips=sns.load_dataset('tips')  ## we are loading inbuild dataset
#print(df.count)
#print(mpg.describe())
#print(df.describe())
#print()
sns.set_theme(style='darkgrid') #graph background 
#tips.to_csv(r"C:\Data Science\python\Seaborn_Test\tips.csv",index=False)
#print(os.getcwd())
#print(f"TOtal {tips["total_bill"].sum()}")
print(plt.figure(figsize=(8, 6)))
#df=pd.read_csv(r"C:\Data Science\python\Seaborn_Test\tips.csv")

sns.scatterplot(data=tips,x='total_bill',y='tip',hue='time',size='size',palette='deep')
#Choose color palette
#hue = for time column we have Lunch and dinner value so choose diff color for each
plt.title('Scatterplot of Total Bill vs Tip"')
plt.show()


sns.lineplot(data=tips,x='size',y='total_bill',hue='sex',palette='deep',marker='o') 
#by using marker it will display the circle on point
plt.title("Lineplot of Total Bill vs Size")
plt.show()

sns.lineplot(data=tips,x='size',y='total_bill',hue='sex',ci=None,marker='o')
plt.title("Lineplot of Total Bill vs Size")
plt.show()
#ci -Confidence Interval by default 95%
#ci=None shaded region disappered

sns.barplot(data=tips,x='day',y='total_bill',hue='sex',palette='muted')
#palette = Which colors should Seaborn use?
#muted = Soft, less-intense colors.
plt.title("Barplot of Total Bill by Day")
plt.show()

sns.boxplot(data=tips,x='day',y='tip',hue='smoker',palette='Set2')
plt.title("Boxplot of Tips by Day and Smoker Status")
plt.show()

sns.violinplot(data=tips,x='day',y='total_bill',hue='time',split=True,palette='pastel')
plt.title("Violin Plot of Total Bill by Day and Time")  
#split=True :-Both distributions appear in one violin instead of separate side-by-side violins.
plt.show()

sns.violinplot(data=tips,x='sex',y='tip',hue='time',split=True,palette='dark')
plt.title("Violin Plot of Sex Tip by  Time")
plt.show() 

sns.countplot(data=tips,x='day',hue='smoker',palette='dark')
plt.title("Count Plot of Days by Smoker Status")
plt.show()

sns.countplot(data=tips,x='sex',hue='smoker',palette='bright')
plt.title("Count Plot of Sex by Smoker Status")
plt.show()

sns.regplot(data=tips,x='total_bill',y='tip',scatter_kws={'s':50},line_kws={'color':'red'})
plt.title("Regression Plot of Total Bill vs Tip")   
plt.show()

#scatter_kws	Settings for scatter points
#{}	Python dictionary
#'s'	Marker area
#50	Marker area of 50 points squared /10 Means Small dots /50 -Medium/150-Large

#line_kws	Settings for the regression line
#'color'	Line color
#'red'	Display the line in red

sns.histplot(data=tips, x='total_bill', bins=20, kde=True, color='blue')
plt.title("Histogram of Total Bill with KDE")
plt.show()
#KDE stands for Kernel Density Estimation.
#It adds a smooth curve that estimates the distribution of the data.

#sns.pairplot(tips,) this can also written only tips also
sns.pairplot(data=tips,hue='sex',vars=['total_bill','tip','size'],palette='husl')
plt.suptitle("pair plot: numerberic variables by gender", y=1.02)
plt.show()
#pairplot
#You want to compare:Total bill vs Tip,Total bill vs Size,Tip vs Size
#Instead of writing three separate scatter plots, you can use:

sns.catplot(tips,x='day',y='tip',hue='sex',kind='point',palette='bright')
plt.title("catplot(point):Tips by day and gender")
plt.show()
#kind='point' It tells Seaborn to draw a point plot.

sns.jointplot(tips,x='total_bill',y='tip',kind='scatter',hue='smoker',color='purple',palette='coolwarm')
plt.suptitle("Jointplot: Total Bill vs Tip", y=1.02)
plt.show()
#kind='scatter 'Creates a scatter plot in the center.

sns.jointplot(tips,x='total_bill',y='tip',kind='scatter',hue='smoker',  palette='coolwarm')
plt.suptitle("Jointplot: Total Bill vs Tip", y=1.02)
plt.show()



g = sns.FacetGrid(tips, col='time', row='smoker', margin_titles=True).map(sns.histplot, 'total_bill', bins=20, kde=True).add_legend()
plt.show()
#sns.histplot  (not sns.histplot()) Because we're passing the function itself. FacetGrid will call it for each subset of the dataset.
#FacetGrid creates multiple graphs by dividing a dataset into categories.
#For example, suppose you want to compare restaurant bills for:
#Smokers during Lunch
#Smokers during Dinner
#Non-smokers during Lunch
#Non-smokers during Dinner
#.map(sns.histplot, 'total_bill', bins=20, kde=True) "Draw a histogram of total_bill in every section of the FacetGrid."

sns.stripplot(data=tips, x='day', y='tip', hue='sex', jitter=True, palette='Set1')
plt.title("strip plot: Tips by data and gender")
plt.show()
#jitter=True Jitter changes only the horizontal display positions of dots.
#jitter=True means spreading dots slightly left and right so they don't overlap.

sns.kdeplot(data=tips, x='total_bill',hue='sex', fill=True, palette='tab10')
plt.title("kde plot:Total bill density by gender")
plt.show()
#fill=True means adding color inside the graph, below the KDE curve.
#Imagine drawing a mountain.
#fill=False → You see only the mountain's outline.
#fill=True → The area below the mountain's outline is colored.
#palette='tab10' tells Seaborn which colors to use.