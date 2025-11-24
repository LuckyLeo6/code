import os
import itertools
import pandas as pd

# 文件路径
data_path = r"/home/honghaoyan/DavidKing/co-cable_recognition/qujing_cable_data_selected"

# 获取文件夹路径列表
folder_paths = [os.path.join(data_path, folder) for folder in os.listdir(data_path)]

# 正样本对和负样本对
positive_pairs = []
negative_pairs = []

# 遍历每个文件夹
num_folders = len(folder_paths)
for i in range(num_folders):
    folder_path = folder_paths[i]
    file_names = os.listdir(folder_path)

    # 构建正样本对
    for pair in itertools.combinations(file_names, 2):
        positive_pairs.append((os.path.join(folder_path, pair[0]), os.path.join(folder_path, pair[1])))

    # 构建负样本对
    for l in range(i+1, num_folders):
        negative_folder_path = folder_paths[l]
        negative_file_names = os.listdir(negative_folder_path)
        for m in range(len(file_names)):
            for n in range(len(negative_file_names)):
                negative_pairs.append((os.path.join(folder_path, file_names[m]),
                                       os.path.join(negative_folder_path, negative_file_names[n])))

# 创建DataFrame并保存为CSV文件
columns = ["fiber1", "fiber2"]

# 构建正样本DataFrame
positive_df = pd.DataFrame(positive_pairs, columns=columns)
positive_df.to_csv("positive_pairs_qujing_cable_data_selected.csv", index=False)

# 构建负样本DataFrame
negative_df = pd.DataFrame(negative_pairs, columns=columns)
negative_df.to_csv("negative_pairs_qujing_cable_data_selected.csv", index=False)

# 输出正负样本对数量
print("Number of positive pairs:", len(positive_pairs))
print("Number of negative pairs:", len(negative_pairs))