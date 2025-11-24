import os
import random
import shutil


def split_files(source_path, train_path, test_path, percentage=0.2):
    # 获取所有文件列表
    all_files = os.listdir(source_path)

    # 计算测试集的数量
    test_count = int(len(all_files) * percentage)

    # 从所有文件中随机选择测试集文件
    test_files = random.sample(all_files, test_count)

    # 创建目标目录
    os.makedirs(train_path, exist_ok=True)
    os.makedirs(test_path, exist_ok=True)

    # 将文件移动到相应目录
    for file_name in all_files:
        source_file = os.path.join(source_path, file_name)
        if file_name in test_files:
            shutil.move(source_file, os.path.join(test_path, file_name))
        else:
            shutil.move(source_file, os.path.join(train_path, file_name))


if __name__ == "__main__":
    # source_directory = r'/home/honghaoyan/DavidKing/co-cable_recognition/0520_test/1_co-cable-fiber-pair'
    # train_directory = r'/home/honghaoyan/DavidKing/co-cable_recognition/qujing_cable_data_selected_with_label/train/1_co-cable'
    # test_directory = r'/home/honghaoyan/DavidKing/co-cable_recognition/qujing_cable_data_selected_with_label/test/1_co-cable'
    source_directory = r'/home/honghaoyan/DavidKing/co-cable_recognition/0520_test/0_non-co-cable-fiber-pair'
    train_directory = r'/home/honghaoyan/DavidKing/co-cable_recognition/qujing_cable_data_selected_with_label/train/0_non-co-cable'
    test_directory = r'/home/honghaoyan/DavidKing/co-cable_recognition/qujing_cable_data_selected_with_label/test/0_non-co-cable'
    split_files(source_directory, train_directory, test_directory, percentage=0.2)
