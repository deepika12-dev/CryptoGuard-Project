import pandas as pd
from sklearn.cluster import KMeans

def detect_clusters(df, n_clusters=3):
    df_cluster = df.copy()
    df_cluster['value'] = df_cluster['value'].astype(float)
    kmeans = KMeans(n_clusters=n_clusters, random_state=0)
    df_cluster['cluster'] = kmeans.fit_predict(df_cluster[['value']])
    return df_cluster
