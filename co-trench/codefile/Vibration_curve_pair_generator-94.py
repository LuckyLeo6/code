# -*- coding: utf-8 -*-
import os
import pandas as pd
import re
import itertools

# 定义数据文件路径
data_path = r"C:\Co-route-DATA\Co-trench\烽火\对找到的同沟数据进行补充\final_generated_pairs\singal"

#data_path = r"C:\Co-route-DATA\Co-trench\烽火\对找到的不同沟数据进行补充\singal"

data_path1 = r"C:\Co-route-DATA\Co-trench\烽火\对找到的同沟数据进行补充\pairs"
# 创建目标文件夹路径
output_path = os.path.join(data_path1, "trench_fiber_pair")
os.makedirs(output_path, exist_ok=True)

# 获取指定文件夹中所有CSV文件
all_files = [f for f in os.listdir(data_path) if f.endswith('.csv')]

print(len(all_files))
#TODO:对不同沟匹配的

# # 检查文件数量是否为偶数
# if len(all_files) % 2 != 0:
#     raise ValueError("文件数量不是偶数，无法配对。")

# # 按顺序两两配对文件
# num_files = len(all_files) // 2  # 将文件数除以2，并转换为整数
# for pair_idx in range(num_files):
#     file1 = all_files[pair_idx]
#     file2 = all_files[pair_idx + num_files]

#     file1_path = os.path.join(data_path, file1)
#     file2_path = os.path.join(data_path, file2)

#     # 读取CSV文件
#     df1 = pd.read_csv(file1_path, header=None)
#     df2 = pd.read_csv(file2_path, header=None)

#     # 获取列数
#     num_columns = min(df1.shape[1], df2.shape[1])

#     # 提取同沟光纤对和非同沟光纤对
#     for col in range(num_columns):
#         # 提取振动曲线并保存
#         df1_col = df1[col]
#         df2_col = df2[col]
#         df_pair = pd.concat([df1_col, df2_col], axis=1)
#         df_pair.columns = [f"L1_dfvs", f"L1_dfvs1"]
#         pair_filename = os.path.join(output_path, f"L{col + 1}_dfvs_pair_{pair_idx + 1}.csv")
#         df_pair.to_csv(pair_filename, index=False)

# print("光纤对提取完成。")

#TODO:对同沟匹配的
# 使用正则表达式匹配文件名
pattern = re.compile(r"improved_channel(\d+)_pair_(\d+)_(\d+)")

# 创建一个字典存储配对的文件
file_dict = {}

for file in all_files:
    match = pattern.match(file)
    if match:
        channel, pair, label = match.groups()
        pair_key = f"{pair}_{label}"
        if pair_key not in file_dict:
            file_dict[pair_key] = {}
        file_dict[pair_key][channel] = file

# 处理配对的文件
for pair_key, channels in file_dict.items():
    if len(channels) == 2:  # 确保有两个配对的文件
        file1 = os.path.join(data_path, channels['1'])
        file2 = os.path.join(data_path, channels['2'])

        # 读取CSV文件
        df1 = pd.read_csv(file1, header=None)
        df2 = pd.read_csv(file2, header=None)

        # 获取列数
        num_columns = min(df1.shape[1], df2.shape[1])

        # 提取同沟光纤对和非同沟光纤对
        for col in range(num_columns):
            # 提取振动曲线并保存
            df1_col = df1[col]
            df2_col = df2[col]
            df_pair = pd.concat([df1_col, df2_col], axis=1)
            df_pair.columns = [f"L1_dfvs", f"L1_dfvs1"]
            pair_filename = os.path.join(output_path, f"L{col+1}_dfvs_pair_{pair_key}.csv")
            df_pair.to_csv(pair_filename, index=False)

print("光纤对提取完成。")
