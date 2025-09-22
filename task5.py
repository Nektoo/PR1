import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer

data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

mean_values = np.mean(df.iloc[:, :-1], axis=0)
print("Середні значення атрибутів:")
print(mean_values)

for col in df.columns[:-1]:
    plt.figure(figsize=(6,3))
    plt.hist(df[col], bins=20, color='skyblue', edgecolor='black')
    plt.title(f'Гістограма {col}')
    plt.xlabel(col)
    plt.ylabel('Частота')
    plt.show()

plt.figure(figsize=(12,6))
df.iloc[:, :-1].boxplot(rot=90)
plt.title('Boxplot всіх атрибутів')
plt.show()

for col in df.columns[:-1]:
    plt.figure(figsize=(6,3))
    plt.hist(df[df['target']==0][col], bins=20, alpha=0.5, label='Злоякісна', color='red')
    plt.hist(df[df['target']==1][col], bins=20, alpha=0.5, label='Доброякісна', color='green')
    plt.title(f'Порівняння {col} за класами')
    plt.xlabel(col)
    plt.ylabel('Частота')
    plt.legend()
    plt.show()

corr_matrix = df.iloc[:, :-1].corr()
print("Кореляційна матриця атрибутів:")
print(corr_matrix)

import seaborn as sns
plt.figure(figsize=(12,10))
sns.heatmap(corr_matrix, annot=False, cmap='coolwarm')
plt.title('Теплова карта кореляційної матриці')
plt.show()