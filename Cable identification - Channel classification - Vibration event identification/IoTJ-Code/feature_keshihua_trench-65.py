import matplotlib.pyplot as plt
import numpy as np
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.decomposition import FastICA
import pandas as pd

# 读取数据
datapath = 'D:/das_events_classification/trench/pca_feature_data.csv'
dataset = pd.read_csv(datapath, header=None)
X = dataset.iloc[:, :32].values  # 特征矩阵
y = dataset.iloc[:, -1].values  # 目标变量
plt.rcParams['font.family'] = 'Times New Roman'  # 设置全局字体为 Times New Roman
plt.rcParams['font.size'] = 18 # 设置字体大小为12
# PCA降维到二维
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X)

# 绘制二维散点图
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
for i in range(1, 4):  # 假设只有三类数据
    ax.scatter(X[y == i, 0], X[y == i, 1], X[y == i, 2], label='Trench '+str(i))

# plt.title('PCA Visualization of Data')
# plt.xlabel('Principal Component 1')
# plt.ylabel('Principal Component 2')
# 修改图例中的标签内容
plt.legend(labels=['Trench 1', 'Trench 2', 'Trench 3'], bbox_to_anchor=(1.02, 0.5), loc='center left')
plt.savefig('trench/pca_feature_with_pca_left_legend.jpg', dpi=300, bbox_inches='tight')
plt.show()

# LDA降维到2维
lda = LDA(n_components=2)
X_lda = lda.fit_transform(X, y)
# X_lda = X
# 绘制二维散点图
plt.figure(figsize=(8, 6))
for i in range(1, 4):  # 假设只有三类数据
    plt.scatter(X_lda[y == i, 0], X_lda[y == i, 1], label='Trench '+str(i))

# plt.title()
# plt.xlabel()
# plt.ylabel()
# 修改图例中的标签内容
plt.legend(labels=['Trench 1', 'Trench 2', 'Trench 3'], bbox_to_anchor=(1.02, 0.5), loc='center left')
plt.savefig('trench/pca_feature_with_lda_left_legend.jpg', dpi=300, bbox_inches='tight')
plt.show()


# # ICA降维到二维
# ica = FastICA(n_components=2)
# X_ica = ica.fit_transform(X)
#
# # 绘制二维散点图
# plt.figure(figsize=(8, 6))
# for i in range(1, 4):  # 假设只有三类数据
#     plt.scatter(X_ica[y == i, 0], X_ica[y == i, 1], label='Trench '+str(i))
#
# plt.title('ICA Visualization of Data')
# plt.xlabel('IC 1')
# plt.ylabel('IC 2')
# # 修改图例中的标签内容
# plt.legend(labels=['Trench 1', 'Trench 2', 'Trench 3'])
# plt.show()

