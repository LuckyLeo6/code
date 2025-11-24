import json
import numpy as np
from matplotlib import pyplot as plt

# 读取JSON文件
with open('TG-number.json', 'r') as f:
    data = json.load(f)

with open('N-TG-number.json', 'r') as f1:
    N_data = json.load(f1)

# 获取 "value" 键对应的值（一个包含多个列表的列表）
values = data.get('value', [])
N_values = N_data.get('value', [])

# 将 "value" 列表按照 10 个为一组的方式分割
grouped_values = [values[i:i + 10] for i in range(0, len(values), 10)]
N_grouped_values = [N_values[i:i + 10] for i in range(0, len(N_values), 10)]

# 初始化两个 2D 数组
sum_list = np.zeros((len(grouped_values), 8))
n_sum_list = np.zeros((len(N_grouped_values), 8))

# 计算每个子列表的总和
for n in range(len(grouped_values)):
    total_sum = np.zeros(8)
    for j in range(len(grouped_values[n])):
        total_sum = total_sum + grouped_values[n][j][:8]
    sum_list[n] = total_sum
print("sum_list",sum_list)

for n in range(len(N_grouped_values)):
    n_total_sum = np.zeros(8)
    for j in range(len(N_grouped_values[n])):
        n_total_sum = n_total_sum + N_grouped_values[n][j][:8]
    n_sum_list[n] = n_total_sum
print("n_sum_list",n_sum_list)
# 计算各列的平均值并进行归一化
dtw_date_sum = (sum_list[:, 0] + n_sum_list[:, 1]) / 200
OS_date_sum = (sum_list[:, 2] + n_sum_list[:, 3]) / 200
COS_date_sum = (sum_list[:, 4] + n_sum_list[:, 5]) / 200
total_sum = (sum_list[:, 6] + n_sum_list[:, 7]) / 200
weight_total_sum = (sum_list[:, 8] + n_sum_list[:, 9]) / 200
# 创建折线图
plt.figure(figsize=(10, 6))
plt.plot(weight_total_sum, marker='*', linestyle='-', color='yellow', label='weight_total_sum')
plt.plot(total_sum, marker='o', linestyle='-', color='red', label='total_date')
plt.plot(OS_date_sum, marker='s', linestyle='--', color='blue', label='OS_date')
plt.plot(COS_date_sum, marker='^', linestyle='-.', color='green', label='COS_date')
plt.plot(dtw_date_sum, marker='x', linestyle=':', color='orange', label='dtw_date')

# 添加标题和标签
plt.title('Accuracy')
plt.xlabel('Round')
plt.ylabel('Value')

# 显示图形
plt.grid(True)
plt.tight_layout()

# 添加图例
plt.legend()

plt.savefig(f"总.png")
plt.show()
