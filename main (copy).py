
# ЗАКОММЕНТИРОВАННЫЙ ИСХОДНЫЙ КОД (строки 1-6)
# import matplotlib.pyplot as plt
# fig, ax = plt.subplots()
# ax.plot([1, 2, 3, 4], [1, 4, 2, 5])
# plt.ylabel('some numbers')
# plt.savefig("diagram.png")
# plt.figure()


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # для 3D-графиков
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import random


np.random.seed(42)
random.seed(42)

n_samples = 300
# Признак 1: равномерное распределение в [-10, 1]
param1 = np.random.uniform(-10, 1, n_samples)
# Признак 2: равномерное распределение в [1, 2]
param2 = np.random.uniform(1, 2, n_samples)
# Признак 3: случайные категории "отрицательное значение" / "положительное значение"
categories = np.random.choice(["отрицательное значение", "положительное значение"], n_samples)

# Преобразуем категории в числовой признак: -1 для отрицательного, +1 для положительного
param3_num = np.array([-1 if cat == "отрицательное значение" else 1 for cat in categories])

# Собираем DataFrame для удобства
df = pd.DataFrame({
    'param1': param1,
    'param2': param2,
    'param3_cat': categories,
    'param3_num': param3_num
})

print("Первые 5 строк сгенерированных данных:")
print(df.head())


# Используем три числовых признака (param1, param2, param3_num)
X = df[['param1', 'param2', 'param3_num']].values

inertias = []
K_range = range(1, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X)
    inertias.append(kmeans.inertia_)

# Визуализируем метод локтя
plt.figure(figsize=(8, 5))
plt.plot(K_range, inertias, 'bo-')
plt.xlabel('Количество кластеров (k)')
plt.ylabel('Инерция (сумма квадратов расстояний)')
plt.title('Метод локтя для выбора оптимального k')
plt.grid(True)
plt.savefig("elbow_custom.png")
plt.show()

# По графику выбираем k=3 (точка перегиба)
optimal_k = 3
print(f"\nОптимальное количество кластеров по методу локтя: {optimal_k}")


kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
kmeans.fit(X)
y_kmeans = kmeans.predict(X)
df['cluster'] = y_kmeans


print("\n=== РЕЗУЛЬТАТЫ КЛАСТЕРИЗАЦИИ ===")
print("1. Набор данных (первые 10 точек):\n", X[:10])
print("\n2. Предсказанные кластеры для первых 10 точек:\n", y_kmeans[:10])
print("\n3. Координаты центроидов:\n", kmeans.cluster_centers_)
print("\n4. Внутрикластерная сумма квадратов (inertia):", kmeans.inertia_)
print("\n5. Количество итераций для сходимости:", kmeans.n_iter_)

unique, counts = np.unique(y_kmeans, return_counts=True)
print("\n6. Размер каждого кластера (количество точек):")
for cluster, count in zip(unique, counts):
    print(f"   Кластер {cluster}: {count} точек")

# Коэффициент силуэта (качество кластеризации)
sil_score = silhouette_score(X, y_kmeans)
print(f"\n7. Коэффициент силуэта: {sil_score:.3f} (чем ближе к 1, тем лучше)")


fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Цветовая карта для кластеров
colors = plt.cm.tab10(np.linspace(0, 1, optimal_k))

# Для каждого кластера отдельно
for cluster in range(optimal_k):
    cluster_data = df[df['cluster'] == cluster]
    ax.scatter(cluster_data['param1'], cluster_data['param2'], cluster_data['param3_num'],
               c=[colors[cluster]], marker='o', s=50, alpha=0.7,
               label=f'Кластер {cluster}')

# Центроиды (крупные точки с чёрной обводкой)
ax.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], kmeans.cluster_centers_[:, 2],
           marker='*', s=300, c='black', edgecolors='white', label='Центроиды')

ax.set_xlabel('Параметр 1 (диапазон [-10, 1])')
ax.set_ylabel('Параметр 2 (диапазон [1, 2])')
ax.set_zlabel('Параметр 3 (отрицательное = -1, положительное = +1)')
ax.set_title(f'3D-кластеризация методом K-means (k={optimal_k})')
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig("clusters_3d_custom.png")
plt.show()

print("\n3D-график сохранён как 'clusters_3d_custom.png'")