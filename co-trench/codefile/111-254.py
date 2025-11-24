# -*- coding: gbk -*-
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from dtw import *
from scipy.spatial.distance import euclidean
from scipy.spatial.distance import cosine
from sklearn.metrics import confusion_matrix, f1_score
import shutil
import random
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 设置字体为微软雅黑

# 计算两个时间序列之间的动态时间弯曲（DTW）距离
def dtw_distance(s1, s2):
    alignment = dtw(s1, s2, keep_internals=True)
    return alignment.distance

# 计算两个时间序列之间的欧氏距离
def euclidean_distance(s1, s2):
    return euclidean(s1, s2)

# 计算两个时间序列之间的余弦相似度
def cosine_similarity(s1, s2):
    return 1 - cosine(s1, s2)

# 加载CSV文件并计算距离/相似度
def process_folder(folder_path, label, method='dtw'):
    similarities = []
    files = os.listdir(folder_path)
    for file in files:
        if file.endswith('.csv'):
            filepath = os.path.join(folder_path, file)
            df = pd.read_csv(filepath)
            if 'L1_dfvs' in df.columns and 'L1_dfvs1' in df.columns:
                s1 = df['L1_dfvs'].values
                s2 = df['L1_dfvs1'].values
                if method == 'dtw':
                    distance = dtw_distance(s1, s2)
                elif method == 'euclidean':
                    distance = euclidean(s1, s2)
                elif method == 'cosine':
                    distance = cosine_similarity(s1, s2)
                similarities.append((file, distance, label))
    return similarities

def process_all_folders(folders, labels, method='dtw'):
    all_similarities = []
    for folder, label in zip(folders, labels):
        similarities = process_folder(folder, label, method)
        all_similarities.extend(similarities)
    return all_similarities

def calculate_metrics(df, threshold):
    df['Predicted Label'] = (df['Normalized Similarity'] >= threshold).astype(int)
    cm = confusion_matrix(df['Label'], df['Predicted Label'], labels=[0, 1])
    accuracy = (cm[0, 0] + cm[1, 1]) / cm.sum()
    f1 = f1_score(df['Label'], df['Predicted Label'], labels=[0, 1])
    return accuracy, f1, cm

def find_best_threshold(df, thresholds):
    best_accuracy = 0
    best_f1 = 0
    best_threshold = 0
    for threshold in thresholds:
        accuracy, f1, _ = calculate_metrics(df, threshold)
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_f1 = f1
            best_threshold = threshold
    return best_threshold, best_accuracy, best_f1

def divide_files_into_subfolders(folder_path, num_subfolders):
    subfolder_prefix = 'subfolder_'
    subfolders_exist = all(os.path.exists(os.path.join(folder_path, f"{subfolder_prefix}{i+1}")) for i in range(num_subfolders))
    
    if subfolders_exist:
        subfolder_paths = [os.path.join(folder_path, f"{subfolder_prefix}{i+1}") for i in range(num_subfolders)]
        print("Subfolders already exist. CSV files in each subfolder:")
        for subfolder_path in subfolder_paths:
            files_in_subfolder = [f for f in os.listdir(subfolder_path) if f.endswith('.csv')]
            print(f"Files in {subfolder_path}:\n", files_in_subfolder)
        return subfolder_paths
    else:
        # 列出文件夹中的所有 CSV 文件
        files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]
        print("Files found in the folder:\n", files)
        
        # 如果没有找到文件，输出提示信息并返回空列表
        if not files:
            print("No CSV files found in the folder.")
            return []

        # 随机打乱文件顺序
        random.shuffle(files)
        print("Shuffled files:\n", files)

        subfolder_paths = []
        files_per_subfolder = len(files) // num_subfolders

        for i in range(num_subfolders):
            subfolder_path = os.path.join(folder_path, f'subfolder_{i+1}')
            os.makedirs(subfolder_path, exist_ok=True)
            subfolder_paths.append(subfolder_path)

            for j in range(files_per_subfolder):
                if files:
                    file = files.pop()
                    shutil.move(os.path.join(folder_path, file), os.path.join(subfolder_path, file))

        # 将剩余的文件分配到子文件夹中
        while files:
            for subfolder_path in subfolder_paths:
                if not files:
                    break
                file = files.pop()
                shutil.move(os.path.join(folder_path, file), os.path.join(subfolder_path, file))

        return subfolder_paths

def train_and_evaluate(folders, labels, num_epochs, output_path):
    dtw_accuracies = []
    euclidean_accuracies = []
    cosine_accuracies = []
    overall_accuracies = []
    dtw_f1_scores = []
    euclidean_f1_scores = []
    cosine_f1_scores = []
    overall_f1_scores = []

    results = []

    subfolders_per_epoch = []
    
    for folder in folders:
        subfolders = divide_files_into_subfolders(folder, num_epochs)
        subfolders_per_epoch.append(subfolders)
    
    for epoch in range(num_epochs):
        current_folders = [subfolders[epoch] for subfolders in subfolders_per_epoch]

        similarities_dtw = process_all_folders(current_folders, labels, method='dtw')
        similarities_ed = process_all_folders(current_folders, labels, method='euclidean')
        similarities_cs = process_all_folders(current_folders, labels, method='cosine')

        df_similarities_dtw = pd.DataFrame(similarities_dtw, columns=['File', 'Similarity', 'Label'])
        df_similarities_ed = pd.DataFrame(similarities_ed, columns=['File', 'Similarity', 'Label'])
        df_similarities_cs = pd.DataFrame(similarities_cs, columns=['File', 'Similarity', 'Label'])

        max_similarity_dtw = df_similarities_dtw['Similarity'].max()
        max_similarity_ed = df_similarities_ed['Similarity'].max()
        max_similarity_cs = df_similarities_cs['Similarity'].max()

        df_similarities_dtw['Normalized Similarity'] = df_similarities_dtw['Similarity'] / max_similarity_dtw
        df_similarities_ed['Normalized Similarity'] = df_similarities_ed['Similarity'] / max_similarity_ed
        df_similarities_cs['Normalized Similarity'] = df_similarities_cs['Similarity'] / max_similarity_cs

        thresholds = np.arange(0, 1, 0.01)

        # 找到DTW的最佳阈值和准确率
        best_threshold_dtw, best_accuracy_dtw, best_f1_dtw = find_best_threshold(df_similarities_dtw, thresholds)

        # 找到欧氏距离的最佳阈值和准确率
        best_threshold_ed, best_accuracy_ed, best_f1_ed = find_best_threshold(df_similarities_ed, thresholds)

        # 找到余弦相似度的最佳阈值和准确率
        best_threshold_cs, best_accuracy_cs, best_f1_cs = find_best_threshold(df_similarities_cs, thresholds)

        overall_accuracy = 0.0805 * best_accuracy_dtw + 0.560 * best_accuracy_ed + 0.3589 * best_accuracy_cs
        overall_f1 = 0.0805 * best_f1_dtw + 0.560 * best_f1_ed + 0.3589 * best_f1_cs

        dtw_accuracies.append(best_accuracy_dtw)
        euclidean_accuracies.append(best_accuracy_ed)
        cosine_accuracies.append(best_accuracy_cs)
        overall_accuracies.append(overall_accuracy)
        dtw_f1_scores.append(best_f1_dtw)
        euclidean_f1_scores.append(best_f1_ed)
        cosine_f1_scores.append(best_f1_cs)
        overall_f1_scores.append(overall_f1)

        print(f"Epoch {epoch + 1}/{num_epochs}:")
        print(f"DTW 相似度阈值: {best_threshold_dtw}, 最高准确率: {best_accuracy_dtw}, F1-score: {best_f1_dtw}")
        print(f"欧氏距离 相似度阈值: {best_threshold_ed}, 最高准确率: {best_accuracy_ed}, F1-score: {best_f1_ed}")
        print(f"余弦相似度 相似度阈值: {best_threshold_cs}, 最高准确率: {best_accuracy_cs}, F1-score: {best_f1_cs}")
        print(f"整体 最高准确率: {overall_accuracy}, F1-score: {overall_f1}")
        print("------------------------------------------------")

        # 保存当前轮次的结果
        results.append({
            'Epoch': epoch + 1,
            'DTW Accuracy': best_accuracy_dtw,
            'Euclidean Accuracy': best_accuracy_ed,
            'Cosine Accuracy': best_accuracy_cs,
            'Overall Accuracy': overall_accuracy,
            'DTW F1-Score': best_f1_dtw,
            'Euclidean F1-Score': best_f1_ed,
            'Cosine F1-Score': best_f1_cs,
            'Overall F1-Score': overall_f1,
            'DTW Threshold': best_threshold_dtw,
            'Euclidean Threshold': best_threshold_ed,
            'Cosine Threshold': best_threshold_cs
        })

    # 将结果保存到CSV文件
    df_results = pd.DataFrame(results)
    df_results.to_csv(output_path, index=False)

    return dtw_accuracies, euclidean_accuracies, cosine_accuracies, overall_accuracies, dtw_f1_scores, euclidean_f1_scores, cosine_f1_scores, overall_f1_scores

# 设置文件夹路径和标签
folders = [r"C:\Co-route-DATA\Co-trench\烽火\对找到的同沟数据进行补充\final_generated_pairs\trench_fiber_pair",
           r"C:\Co-route-DATA\Co-trench\烽火\对找到的不同沟数据进行补充\final\different_files"]
labels = [1, 0]

# 设置训练轮数
num_epochs = 6

# 设置结果保存路径
output_path = r"results.csv"

# 训练并保存准确率
dtw_accuracies, euclidean_accuracies, cosine_accuracies, overall_accuracies, dtw_f1_scores, euclidean_f1_scores, cosine_f1_scores, overall_f1_scores = train_and_evaluate(folders, labels, num_epochs, output_path)

# 绘制准确率图
plt.figure(figsize=(12, 8))
epochs = range(1, num_epochs + 1)

# 绘制准确率
plt.subplot(2, 1, 1)
plt.plot(epochs, dtw_accuracies[::-1], marker='o', label='DTW 最高准确率')
plt.plot(epochs, euclidean_accuracies[::-1], marker='s', label='欧氏距离 最高准确率')
plt.plot(epochs, cosine_accuracies[::-1], marker='D', label='余弦相似度 最高准确率')
plt.plot(epochs, overall_accuracies[::-1], marker='^', label='整体 最高准确率', linestyle='--')
plt.xlabel('训练轮数')
plt.ylabel('准确率')
plt.title('各轮训练下的最高准确率')
plt.legend()
plt.grid(True)

# 绘制F1-score
plt.subplot(2, 1, 2)
plt.plot(epochs, dtw_f1_scores[::-1], marker='o', label='DTW F1-Score')
plt.plot(epochs, euclidean_f1_scores[::-1], marker='s', label='欧氏距离 F1-Score')
plt.plot(epochs, cosine_f1_scores[::-1], marker='D', label='余弦相似度 F1-Score')
plt.plot(epochs, overall_f1_scores[::-1], marker='^', label='整体 F1-Score', linestyle='--')
plt.xlabel('训练轮数')
plt.ylabel('F1-Score')
plt.title('各轮训练下的F1-Score')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("results.jpg")
plt.show()
