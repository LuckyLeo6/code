import json
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#from scipy.spatial.distance import euclidean
from scipy.stats import pearsonr
from number import number

select = number()
# 1. 读取.xls文件
def read_xls_files(selected_files, folder_path):
    # 使用传入的 selected_files 列表和文件夹路径构建完整的路径并读取对应的 .xls 文件
    data_dict = {}
    for file in selected_files:
        if file.endswith('.xls'):
            xls_path = os.path.join(folder_path, file)  # 使用 os.path.join 构建完整路径
            data_dict[file] = pd.read_excel(xls_path, None)
    return data_dict

# 2. 计算三种相似度
def euclidean_distance(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

def cosine_similarity(a, b):
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    return dot_product / (norm_a * norm_b)

def pearson_correlation(a, b):
    return pearsonr(a, b)[1]

# 3. 绘制三个独立的散点图
def plot_individual_scatter(similarity_matrix, threshold,num, title):
    plt.figure(figsize=(10, 8))
    # 获取矩阵的形状
    rows, cols = similarity_matrix.shape
    # 将矩阵展平为一维数组
    flattened_matrix = similarity_matrix.flatten()
    # 创建 x 坐标（矩阵索引）
    x_coords = np.arange(len(flattened_matrix))
    # 创建 y 坐标（矩阵数值大小），仅包括大于阈值的元素
    y_coords = flattened_matrix[flattened_matrix > threshold]
    # 对应的 x 坐标也需要进行相应的筛选
    x_coords_filtered = x_coords[flattened_matrix > threshold]
    plt.scatter(x_coords_filtered, y_coords, color='red', alpha=0.5)  # 使用 alpha 透明度参数
    plt.xlabel('Matrix Index')
    plt.ylabel('Matrix Value')
    plt.title(title)
    plt.savefig(f"p{num}.png")
    plt.show()


if __name__ == '__main__':
    print("执行0")
    folder_path = 'E:\\Computing_Power_Measurement\\同沟同缆\\同沟路由\\Co_trench_data'
    selected_files = select.select_random_files(folder_path,30)

    print(f"随机选择的文件：{selected_files}")
    data_dict = read_xls_files(selected_files,folder_path)
    #print("data_dict", data_dict.items())
    vectors = []
    for file, sheets in data_dict.items():
        for sheet_name, data in sheets.items():
            vectors.append(data.iloc[:, 0].values)

    # 计算三个相似度矩阵
    euclidean_matrix = np.zeros((len(vectors), len(vectors)))
    cosine_matrix = np.zeros((len(vectors), len(vectors)))
    #pearson_matrix = np.zeros((len(vectors), len(vectors)))
    print("执行1")
    for i in range(len(vectors)):
        for j in range(len(vectors)):
            if i == j:
                continue

            euclidean_matrix[i, j] = euclidean_distance(vectors[i], vectors[j])
            #print("ss",vectors[i], vectors[j])
            cosine_matrix[i, j] = cosine_similarity(vectors[i], vectors[j])
            #pearson_matrix[i, j] = pearson_correlation(vectors[i], vectors[j])
    print("执行2")
    # 设置三个阈值
    threshold_euclidean = 0
    threshold_cosine = 0
    threshold_pearson = 0
    print("开始制图")
    # 绘制三个独立的散点图
    plot_individual_scatter(euclidean_matrix, threshold_euclidean,1, 'Euclidean Distance Scatter Plot')
    plot_individual_scatter(cosine_matrix, threshold_cosine,2, 'Cosine Similarity Scatter Plot')
    #plot_individual_scatter(pearson_matrix, threshold_pearson,3, 'Pearson Correlation Scatter Plot')
    # 使用 pandas 保存矩阵到 .csv 文件
    # 转化二维矩阵为一维数组并保存到 .csv 文件
    pd.DataFrame(euclidean_matrix).to_csv('euclidean_matrix.csv', index=False)
    pd.DataFrame(cosine_matrix).to_csv('cosine_matrix.csv', index=False)
    #pd.DataFrame(pearson_matrix).to_csv('pearson_matrix.csv', index=False)


    print("相似度计算和保存完成。")
    print("执行完毕")
