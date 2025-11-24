import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.decomposition import FastICA
import pandas as pd

# 读取数据
datapath = 'D:/das_events_classification/das/fea_16_das_feature_data.csv'
dataset = pd.read_csv(datapath, header=None)
X = dataset.iloc[:, :384].values  # 特征矩阵
y = dataset.iloc[:, -1].values  # 目标变量
plt.rcParams['font.family'] = 'Times New Roman'  # 设置全局字体为 Times New Roman
plt.rcParams['font.size'] = 18 # 设置字体大小为12
# PCA降维到三维
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X)

# 绘制三维散点图
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
for i in range(0, 6):  # 假设只有2类数据
    ax.scatter(X[y == i, 0], X[y == i, 1], X[y == i, 2], label='Trench '+str(i))

# 修改图例中的标签内容
plt.legend(labels=['Background', 'Digging', 'Knocking', 'Watering', 'Shaking', 'Walking'], bbox_to_anchor=(1.02, 0.5), loc='center left')
plt.savefig('das/fea_16_feature_with_pca.jpg', dpi=300, bbox_inches='tight')
plt.show()

# LDA降维到3维
lda = LDA(n_components=3)
X_lda = lda.fit_transform(X, y)
# X_lda = X
# 绘制三维散点图
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
for i in range(0, 6):  # 假设只有2类数据
    ax.scatter(X[y == i, 0], X[y == i, 1], X[y == i, 2], label='Trench '+str(i))

plt.legend(labels=['Background', 'Digging', 'Knocking', 'Watering', 'Shaking', 'Walking'], bbox_to_anchor=(1.02, 0.5), loc='center left')
plt.savefig('das/fea_16_feature_with_lda.jpg', dpi=300, bbox_inches='tight')
plt.show()


# ICA降维到二维
ica = FastICA(n_components=3)
X_ica = ica.fit_transform(X)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
for i in range(0, 6):  # 假设只有2类数据
    ax.scatter(X[y == i, 0], X[y == i, 1], X[y == i, 2], label='Trench '+str(i))

plt.legend(labels=['Background', 'Digging', 'Knocking', 'Watering', 'Shaking', 'Walking'], bbox_to_anchor=(1.02, 0.5), loc='center left')
plt.savefig('das/fea_16_feature_with_ica.jpg', dpi=300, bbox_inches='tight')
plt.show()

