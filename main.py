from fontTools.misc.symfont import C

# ЗАКОММЕНТИРОВАННЫЙ ИСХОДНЫЙ КОД (строки 1-6)
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [1, 4, 2, 5])
plt.ylabel('some numbers')
plt.savefig("диаграмма.png")
plt.figure()

# КОД КЛАСТЕРИЗАЦИИ
from sklearn.datasets import make_blobs
import pandas as pd

# Генерация данных: 200 точек, 4 центра, 2 признака
dataset, classes = make_blobs(n_samples=200, n_features=2, centers=4, cluster_std=0.5, random_state=0)
df = pd.DataFrame(dataset, columns=['var1', 'var2'])
print("Первые 2 строки сгенерированных данных:")
print(df.head(2))

# (Опционально) Метод локтя для определения оптимального числа кластеров
from yellowbrick.cluster import KElbowVisualizer
from sklearn.cluster import KMeans
model = KMeans()
# visualizer = KElbowVisualizer(model, k=(1,12)).fit(df)
# visualizer.show(outpath="elbow.png")

# Обучение модели K-means с 4 кластерами
kmeans = KMeans(n_clusters=4, init='k-means++', random_state=0).fit(df)

# Вывод количества точек в каждом кластере
from collections import Counter
print("\nРаспределение точек по кластерам:")
print(Counter(kmeans.labels_))

# Оценка силуэта (качество кластеризации)
from sklearn.metrics import silhouette_score
score = silhouette_score(df, kmeans.labels_)
print(f"\nКоэффициент силуэта: {score:.3f}")

# Визуализация
import seaborn as sns
import matplotlib.pyplot as plt
sns.scatterplot(data=df, x='var1', y='var2', hue=kmeans.labels_, palette='viridis')
plt.title('Кластеризация методом K-means (4 кластера)')
plt.savefig("scatter.png")
plt.show()



