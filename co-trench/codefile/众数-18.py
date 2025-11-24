import json
from collections import Counter

# 读取JSON文件
with open('N-TG-dtw.json', 'r') as f:
    data = json.load(f)

# 获取values列表
values = data['value']

# 使用Counter统计每个值的出现次数
counter = Counter(values)

# 找到出现次数最多的值（众数）
mode_value = counter.most_common(1)[0][0]
#mode_count = counter.most_common(1)[0][1]

print(f"众数是 {mode_value}。")
