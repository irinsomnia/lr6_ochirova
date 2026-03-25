# Общее задание
import os

S1_ocirova = os.environ["S1_ocirova"]
print(S1_ocirova)

import os

S2_ocirova = os.environ["S2_ocirova"]
print(S2_ocirova)

import os

S3_ocirova = os.environ["S3_ocirova"]
print(S3_ocirova)


#  задание вариант 1
from sympy import *

k, T, C, L = symbols("k C T L")
# линейный способ
C_ost = 1000000  # сумма изменена на 1000000
Am_lst = []
C_ost_lst = []
for i in range(15):  # Диапазон изменён на 15
    Am = (C - L) / T
    C_ost -= Am.subs(
        {C: 1000000, T: 15, L: 0}
    )  # Диапазон изменён на 15, сумма изменена на 1000000
    Am_lst.append(
        round(Am.subs({C: 1000000, T: 15, L: 0}), 2)
    )  # Диапозон изменён на 15, сумма изменена на 1000000
    C_ost_lst.append(round(C_ost, 2))

print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)

# способ уменьшаемого остатка
Aj = 0
C_ost = 1000000  # сумма изменена на 1000000
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(15):  # Диапазон изменён на 15
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs(
        {C: 1000000, T: 15, L: 0, k: 2}
    )  # Диапазон изменён на 15, сумма изменена на 1000000
    Am_lst_2.append(
        round(Am.subs({C: 1000000, T: 15, L: 0, k: 2}), 2)
    )  # Диапозон изменён на 15, сумма изменена на 1000000
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))

print("Am_lst_2:", Am_lst_2)
print("C_ost_lst_2:", C_ost_lst_2)


# Контейнер табличного вывода
import pandas as pd

Y = range(1, 16)  # Диапазон изменён на 16
table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])

print(tfame)
print(tfame2)

# Контейнер визуализации
import numpy as np
import matplotlib.pyplot as plt

plt.plot(
    tfame["Y"], tfame["C_ost_lst"], label="Am"
)  # 1 вопрос: что это за строчка? Ответ: это строчка, которая создаёт график
plt.savefig("chart7.png")
plt.figure()
plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
plt.savefig("chart8.png")

plt.figure()
vals = Am_lst
labels = [
    str(x) for x in range(1, 16)
]  # 2 вопрос: что значит эта строчка Ответ: эта строчка создаёт список строк от 1 до 15
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    autopct="%1.1f%%",
    shadow=True,
    explode=explode,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart9.png")

plt.figure()
vals = Am_lst_2
labels = [str(x) for x in range(1, 16)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    autopct="%1.1f%%",
    shadow=True,
    explode=explode,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart10.png")

plt.figure()
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
plt.bar(
    tfame["Y"], tfame["Am_lst"]
)  # 3 вопрос: для чего эта строчка  Ответ: эта строчка создаёт столбчатую диаграмму
plt.savefig("chart11.jpeg")
plt.figure()
plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
plt.savefig("chart12.png")
plt.figure()
