#общее
#import matplotlib.pyplot as plt

#fig, ax = plt.subplots()
#ax.plot([1, 2, 3, 4], [1, 4, 2, 5])
#plt. ylabel('some numbers')
#plt.savefig('test.png')
#plt.clf()

#from sklearn.datasets import make_blobs
#import pandas as pd
#dataset, classes = make_blobs(n_samples=200, n_features=2, centers=4, cluster_std=0.5, random_state=0)
#df = pd.DataFrame (dataset, columns=['var1','var2'])
#print(df.head(2))

#from yellowbrick.cluster import KElbowVisualizer
#from sklearn.cluster import KMeans
#model = KMeans()
#visualizer = KElbowVisualizer (model, k = (1, 12)).fit(df)
#visualizer.show(outpath='test2.png')
#plt.clf()

#kmeans = KMeans(n_clusters=4, init = 'k-means++', random_state=0).fit(df)
#print (kmeans.labels_)
#print (kmeans.cluster_centers_)
#print (kmeans.inertia_)
#print (kmeans.n_iter_)

#from collections import Counter
#Counter (kmeans.labels_)
#print(Counter(kmeans.labels_))

#import seaborn as sns
#import matplotlib.pyplot as plt
#sns.scatterplot(data=df, x='var1', y='var2', hue=kmeans.labels_)
#plt.savefig('test3.png')
#plt.clf()

#sns.scatterplot (data=df, x="var1", y="var2", hue=kmeans.labels_)
#plt.scatter(kmeans.cluster_centers_[:,0], kmeans.cluster_centers_[:,1], marker = "X", c="r",s=80, label="centroids")
#plt.legend()
#plt.savefig('test4.png')

#индивидуальное
# 1. Блок импорта библиотек и настройки окружения
import matplotlib
matplotlib.use('Agg')          # Установка backend'а для сохранения графиков без GUI
import matplotlib.pyplot as plt

import numpy as np
import pandas as pd

from sklearn.cluster import KMeans
from collections import Counter
import seaborn as sns

# 2. Блок генерации синтетических данных (входные данные)
np.random.seed(0)              # Фиксация seed для воспроизводимости результатов
n_samples = 200                # Количество генерируемых образцов

# Генерация числовых признаков
param1 = np.random.uniform(0.01, 1, n_samples)      # Равномерное распределение от 0.01 до 1
param2 = np.random.uniform(1, 300, n_samples)       # Равномерное распределение от 1 до 300

# Генерация текстового категориального признака
param3_text = np.random.choice(['Самара', 'Тольятти', 'Москва'], size=n_samples)

# 3. Блок преобразования данных (категории -> числа)
mapping = {'Самара': 1, 'Тольятти': 2, 'Москва': 3}   # Словарь для кодирования городов
param3_num = [mapping[x] for x in param3_text]       # Преобразование текста в числовые метки

# 4. Блок формирования DataFrame (структурирование данных)
df = pd.DataFrame({
    'var1': param1,
    'var2': param2,
    'var3_text': param3_text,
    'var3_num': param3_num
})

print(df.head(2))              # Вывод первых двух строк для контроля данных

# 5. Блок подготовки признаков для кластеризации
X = df[['var1', 'var2', 'var3_num']]   # Выбираем числовые признаки, участвующие в кластеризации

# 6. Блок анализа "локтя" для выбора оптимального числа кластеров
inertias = []                  # Список для сумм квадратов внутрикластерных расстояний (inertia)
k_range = range(1, 12)         # Диапазон проверяемых k (от 1 до 11)

for k in k_range:
    model = KMeans(n_clusters=k, random_state=0, n_init=10)   # Создание модели KMeans
    model.fit(X)                                              # Обучение на данных X
    inertias.append(model.inertia_)                           # Сохранение inertia для текущего k

# 7. Блок визуализации и сохранения графика "локтя"
plt.figure()
plt.plot(list(k_range), inertias, 'bo-')   # Построение графика зависимости inertia от k
plt.xlabel('k')
plt.ylabel('Distortion score')
plt.title('Elbow Method')
plt.savefig('var2elbow_plot.png')          # Сохранение графика в файл
plt.close()                                # Закрытие фигуры для освобождения памяти
print("Elbow plot saved as elbow_plot.png")

# 8. Блок кластеризации с фиксированным числом кластеров (k=3)
kmeans = KMeans(n_clusters=3, init='k-means++', random_state=0, n_init=10).fit(X)

# 9. Блок вывода результатов кластеризации
print(kmeans.labels_)           # Метки кластеров для каждого образца
print(kmeans.cluster_centers_)  # Координаты центроидов кластеров
print(kmeans.inertia_)          # Суммарное внутрикластерное расстояние (inertia)
print(kmeans.n_iter_)           # Количество итераций, выполненных алгоритмом
print(Counter(kmeans.labels_))  # Количество объектов в каждом кластере

# 10. Блок визуализации и сохранения точечного графика с кластерами и центроидами
plt.figure()
sns.scatterplot(data=df, x='var1', y='var2', hue=kmeans.labels_)   # Цвет точек по меткам кластеров
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
            marker="X", c="r", s=80, label="centroids")            # Отображение центроидов
plt.grid(True)
plt.legend(loc='upper right')
plt.savefig('var2scatter_plot.png')
plt.close()
print("Scatter plot saved as scatter_plot.png")