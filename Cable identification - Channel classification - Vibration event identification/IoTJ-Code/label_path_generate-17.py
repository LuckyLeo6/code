import os

def create_label_file(test_path, label_file_path):
    with open(label_file_path, 'w') as label_file:
        for folder_name in os.listdir(test_path):
            folder_path = os.path.join(test_path, folder_name)
            if os.path.isdir(folder_path):
                label = folder_name.split('_')[0].lstrip("0")  # 获取类别标签并去除可能的前导零
                for file_name in os.listdir(folder_path):
                    file_path = os.path.join(folder_path, file_name)
                    label_file.write(f"/{folder_name}/{file_name} {label}\n")

if __name__ == "__main__":
    test_directory = r'/home/honghaoyan/DavidKing/Phi-OTDR_dataset_and_codes/das_data_ceshi/test'
    label_file_path = os.path.join(test_directory, 'label.txt')

    create_label_file(test_directory, label_file_path)
