# from sklearn.cluster import KMeans

# def Elbow_Method(X): 
#     inertia = []
#     for k in range(1, 15): 
#         model = KMeans(n_clusters=k, n_init=10, random_state=42)
#         model.fit(X)
#         inertia.append(model.inertia_)


#     diff = []

#     for i in range(1, len(inertia)):
#         diff.append(inertia[i-1] - inertia[i])

    
#     optimal_k = diff.index(max(diff)) + 2 
    
#     return optimal_k



import numpy as np
from sklearn.cluster import KMeans

def Elbow_Method(X, max_k=15):
    inertia = []

    for k in range(1, max_k + 1):
        model = KMeans(n_clusters=k, n_init=10, random_state=42)
        model.fit(X)
        inertia.append(model.inertia_)

    x = np.arange(1, max_k + 1)
    y = np.array(inertia)

    x_norm = (x - x.min()) / (x.max() - x.min())
    y_norm = (y - y.min()) / (y.max() - y.min())

    distances = np.abs(y_norm - (y_norm[0] + (y_norm[-1] - y_norm[0]) * x_norm))
    
    optimal_k = x[np.argmax(distances)]

    return optimal_k