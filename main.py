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

import os
import random
from datetime import datetime, timedelta



logs = []
start = datetime(2026, 4, 1)

for i in range(30):
    ip = "203.0.113." + str(random.randint(1,100)) if i % 4 == 0 else "192.168." + str(random.randint(0,255)) + "." + str(random.randint(0,255))
    action = ["вход", "создать_вм", "удалить_вм", "изменение данных"][random.randint(0,3)]
    success = False if (action == "вход" and i % 5 == 0) else True
    logs.append({
        "время": (start + timedelta(hours=i)).strftime("%Y-%m-%d %H:%M:%S"),
        "пользователь": "admin" + str(random.randint(1,4)),
        "действие": action,
        "источник_ip": ip,
        "успех": success
    })


f = open("logs.txt", "w", encoding="utf-8")
f.write("время;пользователь;действие;источник_ip;успех\n")
for rec in logs:
    f.write(f"{rec['время']};{rec['пользователь']};{rec['действие']};{rec['источник_ip']};{rec['успех']}\n")
f.close()

suspicious = sum(1 for rec in logs if rec["источник_ip"].startswith("203.0.113."))
failed_login = sum(1 for rec in logs if rec["действие"] == "вход" and not rec["успех"])
risk_score = suspicious * 2 + failed_login * 3
risk_level = "высокий" if risk_score > 25 else "средний" if risk_score > 12 else "низкий"


f = open("stats.txt", "w", encoding="utf-8")
f.write(f"Всего записей: {len(logs)}\n")
f.write(f"Подозрительных IP: {suspicious}\n")
f.write(f"Неудачных входов: {failed_login}\n")
f.write(f"Оценка риска: {risk_score}\n")
f.write(f"Уровень риска: {risk_level}\n")
f.close()

print(f"Расчёт завершён. Уровень риска: {risk_level}")

import pandas as pd

f = open("logs.txt", "r", encoding="utf-8")
lines = f.readlines()
f.close()

headers = lines[0].strip().split(";")
data = [line.strip().split(";") for line in lines[1:] if line.strip()]
df = pd.DataFrame(data, columns=headers)

print("Таблица событий:")
print(df.head(10).to_string(index=False))

f = open("stats.txt", "r", encoding="utf-8")
print("\nСтатистика рисков:")
print(f.read())
f.close()

import matplotlib.pyplot as plt

f = open("logs.txt", "r", encoding="utf-8")
lines = f.readlines()
f.close()
data = [line.strip().split(";") for line in lines[1:] if line.strip()]


days = {}
for rec in data:
    date = rec[0].split()[0]
    days[date] = days.get(date, 0) + 1

plt.figure()
plt.bar(days.keys(), days.values())
plt.xticks(rotation=45)
plt.title("События по дням")
plt.tight_layout()
plt.savefig("events_by_day.png")

actions = {}
for rec in data:
    act = rec[2]
    actions[act] = actions.get(act, 0) + 1

plt.figure()
plt.pie(actions.values(), labels=actions.keys(), autopct='%1.1f%%')
plt.title("Действия администраторов")
plt.savefig("actions_pie.png")


success = sum(1 for rec in data if rec[2] == "вход" and rec[4] == "True")
failed = sum(1 for rec in data if rec[2] == "вход" and rec[4] == "False")

plt.figure()
plt.bar(["Успешные", "Неудачные"], [success, failed])
plt.title("Результаты входов")
plt.savefig("logins.png")

print("Графики сохранены")