import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('regenerated_landslide_risk_dataset.csv')

# Graph 1 - Landslide Risk Count
plt.figure(figsize=(8, 5))
df['Landslide Risk Prediction'].value_counts().plot(kind='bar', color=['green', 'orange', 'red'])
plt.title('Landslide Risk Distribution')
plt.xlabel('Risk Level')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('graph1_risk_distribution.png')
plt.show()
print("Graph 1 saved!")

# Graph 2 - Rainfall vs Landslide Risk
plt.figure(figsize=(8, 5))
sns.boxplot(x='Landslide Risk Prediction', 
            y='Precipitation (mm)', 
            data=df,
            palette=['green', 'orange', 'red'])
plt.title('Rainfall vs Landslide Risk')
plt.xlabel('Risk Level')
plt.ylabel('Precipitation (mm)')
plt.tight_layout()
plt.savefig('graph2_rainfall_risk.png')
plt.show()
print("Graph 2 saved!")

# Graph 3 - Elevation vs Landslide Risk
plt.figure(figsize=(8, 5))
sns.boxplot(x='Landslide Risk Prediction',
            y='Elevation (m)',
            data=df,
            palette=['green', 'orange', 'red'])
plt.title('Elevation vs Landslide Risk')
plt.xlabel('Risk Level')
plt.ylabel('Elevation (m)')
plt.tight_layout()
plt.savefig('graph3_elevation_risk.png')
plt.show()
print("Graph 3 saved!")

# Graph 4 - Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df.drop('Landslide Risk Prediction', axis=1).corr(),
            annot=True,
            cmap='coolwarm',
            fmt='.2f')
plt.title('Feature Correlation Heatmap')
plt.tight_layout()
plt.savefig('graph4_heatmap.png')
plt.show()
print("Graph 4 saved!")