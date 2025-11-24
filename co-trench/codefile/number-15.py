import os
import random

class number:
    def select_random_files(self,folder_path, num_files):
        # 获取文件夹内所有文件名
        all_files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

        # 确保请求的文件数量不超过实际文件数量
        num_files = min(num_files, len(all_files))

        # 随机选择文件
        selected_files = random.sample(all_files, num_files)

        return selected_files

