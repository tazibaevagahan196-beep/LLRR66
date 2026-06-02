# #ЗАДАНИЕ ЛР_3 СЕКРЕТНЫЕ КЛЮЧИ 1 часть
# import os
# my_secret_1=os.environ['MY_SECRET']
# my_secret_2=os.environ['MY_SECRET_2']
# my_secret_3=os.environ['TAZHIBAEV_1']
# my_secret_4=os.environ['TAZHIBAEV_2']

# print(my_secret_1,my_secret_2,my_secret_3,my_secret_4)

# from sympy import *
# import pandas as pd
# import matplotlib.pyplot as plt
# #2 часть задания (Проверяет Виктор)
# ##  ИНДИВИДУАЛЬНАЯ ЧАСТЬ ЗАДАНИЯ (3 Вариант)
# k, T, C, L = symbols('k T C L')
# C_ost = 20000
# Am_lst, C_ost_lst = [], []
# for i in range(6):
#     Am = (C - L) / T #Что это означает?
#     # формула расчета платежа
#     val = float(Am.subs({C: 50000, T: 9, L: 0}))
#     C_ost -= val
#     Am_lst.append(round(val, 2))
#     C_ost_lst.append(round(float(C_ost), 2))
# print('Am_lst=', Am_lst)
# print('C_ost_lst=', C_ost_lst)
# #Все правильно 5, изменилось C_ost = 20000 и T = 6

# #2 способ
# Aj = 0
# C_ost = 50000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(9):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 50000, T: 9, k: 2})
#     Am_lst_2.append(round(Am.subs({C: 50000, T: 9, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print('Am_lst_2=', Am_lst_2)
# print('C_ost_lst_2=', C_ost_lst_2)
# #Все правильно 5, изменилось C_ost = 20000 и T = 6



# #Табличный вывод
# Y = range(1, 10) #Что это означает?
# # цикл от 1 о 7
# table1 = list(zip(Y, C_ost_lst, Am_lst))
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=['Y', 'C_ost_lst', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns=['Y', 'C_ost_lst_2', 'Am_lst_2'])
# print(tfame)
# print(tfame2)

# #Контейнер визуализации
# plt.plot(tfame['Y'], tfame['C_ost_lst'], label='Am')
# plt.savefig('chart2_1.png')
# plt.figure()# что это означает?
# plt.plot(tfame2['Y'], tfame2['C_ost_lst_2'], label='Am2')
# plt.savefig('chart2_2.png')
# plt.figure()

# vals = Am_lst
# labels = [str(x) for x in range(1, len(vals) + 1)]
# explode = tuple(0.1 for _ in vals)
# fig, ax = plt.subplots()
# ax.pie(vals,
#        labels=labels,
#        autopct='%1.1f%%',
#        shadow=True,
#        explode=explode,
#        wedgeprops={
#            'lw': 1,
#            'ls': '--',
#            'edgecolor': "k"
#        },
#        rotatelabels=True)
# ax.axis('equal')
# plt.savefig('chart2_3.png')
# plt.figure()

# vals = Am_lst_2
# labels = [str(x) for x in range(1, 10)]
# #Все правильно str(x) for x in range(1, 7), 5
# explode = (0.1, 0.1, 0.1, 0.1, 0.1,0.1,0.1,0.1,0.1)
# fig, ax = plt.subplots() #что это означает?
# ax.pie(vals,
#        explode=explode,
#        labels=labels,
#        autopct='%1.1f%%',
#        shadow=True,
#        wedgeprops={
#            'lw': 1,
#            'ls': '--',
#            'edgecolor': "k"
#        },
#        rotatelabels=True)
# ax.axis('equal')
# plt.savefig('chart2_4.png')
# plt.figure()

# plt.figure()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))#что это означает?
# tfame = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
# plt.bar(tfame['Y'], tfame['Am_lst'])
# plt.savefig('chart2_5.png')
# plt.figure()
# plt.bar(tfame2['Y'], tfame2['Am_lst_2'])
# plt.savefig('chart2_6.png')
# plt.figure()

## ИНДИВИДУАЛЬНАЯ ЧАСТЬ 
# import os
# import random
# from datetime import datetime, timedelta



# logs = []
# start = datetime(2026, 4, 1)

# for i in range(30):
#     ip = "203.0.113." + str(random.randint(1,100)) if i % 4 == 0 else "192.168." + str(random.randint(0,255)) + "." + str(random.randint(0,255))
#     action = ["вход", "создать_вм", "удалить_вм", "изменение данных"][random.randint(0,3)]
#     success = False if (action == "вход" and i % 5 == 0) else True
#     logs.append({
#         "время": (start + timedelta(hours=i)).strftime("%Y-%m-%d %H:%M:%S"),
#         "пользователь": "admin" + str(random.randint(1,4)),
#         "действие": action,
#         "источник_ip": ip,
#         "успех": success
#     })


# f = open("logs.txt", "w", encoding="utf-8")
# f.write("время;пользователь;действие;источник_ip;успех\n")
# for rec in logs:
#     f.write(f"{rec['время']};{rec['пользователь']};{rec['действие']};{rec['источник_ip']};{rec['успех']}\n")
# f.close()

# suspicious = sum(1 for rec in logs if rec["источник_ip"].startswith("203.0.113."))
# failed_login = sum(1 for rec in logs if rec["действие"] == "вход" and not rec["успех"])
# risk_score = suspicious * 2 + failed_login * 3
# risk_level = "высокий" if risk_score > 25 else "средний" if risk_score > 12 else "низкий"


# f = open("stats.txt", "w", encoding="utf-8")
# f.write(f"Всего записей: {len(logs)}\n")
# f.write(f"Подозрительных IP: {suspicious}\n")
# f.write(f"Неудачных входов: {failed_login}\n")
# f.write(f"Оценка риска: {risk_score}\n")
# f.write(f"Уровень риска: {risk_level}\n")
# f.close()

# print(f"Расчёт завершён. Уровень риска: {risk_level}")

# import pandas as pd

# f = open("logs.txt", "r", encoding="utf-8")
# lines = f.readlines()
# f.close()

# headers = lines[0].strip().split(";")
# data = [line.strip().split(";") for line in lines[1:] if line.strip()]
# df = pd.DataFrame(data, columns=headers)

# print("Таблица событий:")
# print(df.head(30).to_string(index=False))

# f = open("stats.txt", "r", encoding="utf-8")
# print("\nСтатистика рисков:")
# print(f.read())
# f.close()

# import matplotlib.pyplot as plt

# f = open("logs.txt", "r", encoding="utf-8")
# lines = f.readlines()
# f.close()
# data = [line.strip().split(";") for line in lines[1:] if line.strip()]




# days = {}
# for rec in data:
#     date = rec[0].split()[0]
#     days[date] = days.get(date, 0) + 1

# plt.figure()
# plt.bar(days.keys(), days.values())
# plt.xticks(rotation=45)
# plt.title("События по дням")
# plt.tight_layout()
# plt.savefig("диаграмма по дням.png")

# actions = {}
# for rec in data:
#     act = rec[2]
#     actions[act] = actions.get(act, 0) + 1

# plt.figure()
# plt.pie(actions.values(), labels=actions.keys(), autopct='%1.1f%%')
# plt.title("Действия администраторов")
# plt.savefig("круговая диаграмма.png")


# success = sum(1 for rec in data if rec[2] == "вход" and rec[4] == "True")
# failed = sum(1 for rec in data if rec[2] == "вход" and rec[4] == "False")

# plt.figure()
# plt.bar(["Успешные", "Неудачные"], [success, failed])
# plt.title("Результаты входов")
# plt.savefig("результаты входов.png")

# print("Графики сохранены")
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