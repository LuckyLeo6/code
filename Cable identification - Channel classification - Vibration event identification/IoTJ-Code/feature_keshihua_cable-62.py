import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.decomposition import FastICA
import pandas as pd

# 读取数据
datapath = 'D:/das_events_classification/cable/ica_feature_data.csv'
dataset = pd.read_csv(datapath, header=None)
X = dataset.iloc[:, :16].values  # 特征矩阵
y = dataset.iloc[:, -1].values  # 目标变量
plt.rcParams['font.family'] = 'Times New Roman'  # 设置全局字体为 Times New Roman
plt.rcParams['font.size'] = 26 # 设置字体大小为12
# PCA降维到三维
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X)

# 绘制三维散点图
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
for i in range(4, 6):  # 假设只有2类数据
    ax.scatter(X[y == i, 0], X[y == i, 1], X[y == i, 2], label='Trench '+str(i))

# plt.title('PCA Visualization of Data')
# plt.xlabel('Principal Component 1')
# plt.ylabel('Principal Component 2')
# 修改图例中的标签内容
plt.legend(labels=['Co-cable fibers', 'Non-co-cable fibers'], bbox_to_anchor=(0.5, 1.1), loc='upper center')
plt.savefig('cable/ica_feature_with_pca.jpg', dpi=300, bbox_inches='tight')
plt.show()

# # 绘制2维散点图
# # PCA降维到2维
# pca = PCA(n_components=2)
# X_pca = pca.fit_transform(X)
# plt.figure(figsize=(8, 6))
# for i in range(4, 6):  # 假设只有三类数据
#     plt.scatter(X_pca[y == i, 0], X_pca[y == i, 1], label='Trench '+str(i))
#
# # 修改图例中的标签内容
# plt.legend(labels=['Co-cable fibers', 'Non-co-cable fibers'])
# plt.savefig('cable/fea_16_feature_with_pca_2d.jpg', dpi=300, bbox_inches='tight')
# plt.show()

# ICA降维到二维
ica = FastICA(n_components=2)
X_ica = ica.fit_transform(X)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
for i in range(4, 6):  # 假设只有2类数据
    ax.scatter(X[y == i, 0], X[y == i, 1], X[y == i, 2], label='Trench '+str(i))

# plt.title('ICA Visualization of Data')
# plt.xlabel('IC 1')
# plt.ylabel('IC 2')
# 修改图例中的标签内容
# 修改图例中的标签内容
plt.legend(labels=['Co-cable fibers', 'Non-co-cable fibers'], bbox_to_anchor=(0.5, 1.1), loc='upper center')
plt.savefig('cable/ica_feature_with_ica_3d.jpg', dpi=300, bbox_inches='tight')
plt.show()

