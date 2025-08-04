import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_blobs

# Generate synthetic crime data
# Adjust n_samples and cluster_std to control data complexity
n_samples = 300
centers = [[1, 1], [-1, -1], [1, -1]]
X, labels_true = make_blobs(n_samples=n_samples, centers=centers, cluster_std=0.5, random_state=42)

crime_data = pd.DataFrame(X, columns=['Latitude', 'Longitude'])
crime_data['Crime_Type'] = np.random.choice(['Theft', 'Assault', 'Vandalism'], size=n_samples) # Add crime type

# Data Preprocessing
scaler = StandardScaler()
scaled_features = scaler.fit_transform(crime_data[['Latitude', 'Longitude']])

# Determine optimal number of clusters using the Elbow Method
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', max_iter=300, n_init=10, random_state=42)
    kmeans.fit(scaled_features)
    wcss.append(kmeans.inertia_)

# Plot the Elbow Method graph
plt.figure(figsize=(8, 6))
plt.plot(range(1, 11), wcss, marker='o', linestyle='--')
plt.title('Elbow Method for Optimal k')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')
plt.savefig('elbow_method.png') # Save the elbow method plot
plt.close()

# Apply K-Means Clustering
kmeans = KMeans(n_clusters=3, init='k-means++', max_iter=300, n_init=10, random_state=42)
crime_data['Cluster'] = kmeans.fit_predict(scaled_features)

# Visualize the clusters
plt.figure(figsize=(10, 8))
sns.scatterplot(x='Latitude', y='Longitude', hue='Cluster', data=crime_data, palette='viridis')
plt.title('Crime Hotspot Clusters')
plt.xlabel('Latitude')
plt.ylabel('Longitude')
plt.savefig('crime_clusters.png') # Save the cluster plot
plt.close()

# Analyze clusters (example: crime type distribution per cluster)
cluster_analysis = crime_data.groupby('Cluster')['Crime_Type'].value_counts().unstack(fill_value=0)
print("\nCrime Type Distribution per Cluster:")
print(cluster_analysis)

# Example: Calculate the centroid of each cluster
cluster_centroids = crime_data.groupby('Cluster')[['Latitude', 'Longitude']].mean()
print("\nCluster Centroids:")
print(cluster_centroids)