from Tonggou import *
from dtw3 import *


def tongG(folder_path):
    print("执行0")
    total_list = []
    total_list.clear()
    xunhuan = 10  # 需要多少对数据
    xun = 10  # 对应画精准率图的数据多少个
    nn_list1 = []
    nn_list2 = []
    nn_list3 = []
    nn_total = []
    nn_list1.clear()
    nn_list2.clear()
    nn_list3.clear()
    nn_total.clear()
    for nn in range(6):
        print("循环次数：", nn)
        for jj in range(xun):  # 为了画图
            total = 0
            dtw_panduan = 0
            euclidean_panduan = 0
            cosine_panduan = 0
            tong = 0
            fei = 0
            tong1 = 0
            fei1 = 0
            dtw_tong = 0
            dtw_fei = 0
            total_tong = 0
            total_fei = 0

            weight_total_tong = 0
            weight_total_fei = 0

            list1 = []
            list2 = []
            list3 = []
            list3.clear()
            list1.clear()
            list2.clear()

            for ii in range(xunhuan):  # 为了挑选10对数据
                selected_files = select.select_random_files(folder_path, 2)

                # print(f"随机选择的文件：{selected_files}")
                data_dict = read_xls_files(selected_files, folder_path)
                dtw_value = dtw_function(data_dict)
                list3.append(dtw_value)
                # print("data_dict", data_dict.items())
                vectors = []
                for file, sheets in data_dict.items():
                    for sheet_name, data in sheets.items():
                        vectors.append(data.iloc[:, 0].values)

                # 计算三个相似度矩阵
                euclidean_matrix = np.zeros((len(vectors), len(vectors)))
                cosine_matrix = np.zeros((len(vectors), len(vectors)))
                # pearson_matrix = np.zeros((len(vectors), len(vectors)))
                for i in range(len(vectors)):
                    for j in range(len(vectors)):
                        if i == j:
                            continue

                        euclidean_matrix[i, j] = euclidean_distance(vectors[i], vectors[j])
                        # print("ss",vectors[i], vectors[j])
                        cosine_matrix[i, j] = cosine_similarity(vectors[i], vectors[j])
                        # pearson_matrix[i, j] = pearson_correlation(vectors[i], vectors[j])

                # print("euclidean_matrix",euclidean_matrix[0][1])
                value1 = euclidean_matrix[0][1]
                list1.append(value1)
                value2 = cosine_matrix[0][1]
                list2.append(value2)

                if dtw_value <= 18384.786138753392:
                    dtw_panduan = 1
                    dtw_tong += 1
                if dtw_value >= 18384.786138753392:
                    dtw_panduan = 0
                    dtw_fei += 1
                if value1 <= 147.75073231228194:
                    euclidean_panduan = 1
                    tong += 1
                if value1 >= 147.75073231228194:
                    euclidean_panduan = 0
                    fei += 1
                if value2 <= 0.9185526878786084:
                    cosine_panduan = 1
                    tong1 += 1
                if value2 >= 0.9185526878786084:
                    cosine_panduan = 0
                    fei1 += 1
                total = dtw_panduan + euclidean_panduan + cosine_panduan
                #新增权重
                weight_total = 0.0805*dtw_panduan + 0.560*euclidean_panduan + 0.3589*cosine_panduan
                if total >= 2:
                    total_tong += 1
                else:
                    total_fei += 1

                if weight_total >= 0.5:
                    weight_total_tong += 1
                else:
                    weight_total_fei += 1
            # 同沟
            # print("数据格式为：dtw同沟概率、dtw不同沟概率、欧式同沟概率、欧式不同沟概率、余弦同沟概率、余弦不同沟概率、总同沟概率、总不同沟概率")
            date0 = [dtw_tong, dtw_fei, tong, fei, tong1, fei1, total_tong, total_fei,weight_total_tong,weight_total_fei]
            total_list.append(date0)

            if jj == 0:
                nn_list1.append(list1)
                nn_list2.append(list2)
                nn_list3.append(list3)
        # N-TG-number.json不同沟精准度文件；TG-number.json同沟精准度文件
        wdata = {'value': total_list}
        # 将字典保存为 JSON 文件
        with open('TG-number.json', 'w') as f:
            json.dump(wdata, f)

    # 创建一个包含该值的字典
    data1 = {'value': list1}
    # 将字典保存为 JSON 文件
    with open('TG-euclidean.json', 'w') as f1:
        json.dump(data1, f1)
    # print("N-TG-cosine_matrix", cosine_matrix[0][1])

    # 创建一个包含该值的字典
    data2 = {'value': list2}
    # 将字典保存为 JSON 文件
    with open('TG-cosine.json', 'w') as f2:
        json.dump(data2, f2)

    # 创建一个包含该值的字典
    data3 = {'value': list3}
    # 将字典保存为 JSON 文件
    with open('TG-dtw.json', 'w') as f3:
        json.dump(data3, f3)
    print("同沟结束")

def N_tongG(folder_path):
    print("执行0")
    total_list = []
    total_list.clear()
    xunhuan = 10  # 需要多少对数据
    xun = 10  # 对应画精准率图的数据多少个
    nn_list1 = []
    nn_list2 = []
    nn_list3 = []
    nn_total = []
    nn_list1.clear()
    nn_list2.clear()
    nn_list3.clear()
    nn_total.clear()
    for nn in range(6):
        print("循环次数：", nn)
        for jj in range(xun):#为了画图

            total = 0
            dtw_panduan = 0
            euclidean_panduan = 0
            cosine_panduan = 0
            tong = 0
            fei = 0
            tong1 = 0
            fei1 = 0
            dtw_tong = 0
            dtw_fei = 0
            total_tong = 0
            total_fei = 0

            weight_total_tong = 0
            weight_total_fei = 0

            list1 = []
            list2 = []
            list3 = []
            list3.clear()
            list1.clear()
            list2.clear()
            for ii in range(xunhuan):#为了挑选10对数据

                selected_files = select.select_random_files(folder_path,2)

                #print(f"随机选择的文件：{selected_files}")
                data_dict = read_xls_files(selected_files,folder_path)
                dtw_value = dtw_function(data_dict)
                list3.append(dtw_value)
                #print("data_dict", data_dict.items())
                vectors = []
                for file, sheets in data_dict.items():
                    for sheet_name, data in sheets.items():
                        vectors.append(data.iloc[:, 0].values)

                # 计算三个相似度矩阵
                euclidean_matrix = np.zeros((len(vectors), len(vectors)))
                cosine_matrix = np.zeros((len(vectors), len(vectors)))
                #pearson_matrix = np.zeros((len(vectors), len(vectors)))
                for i in range(len(vectors)):
                    for j in range(len(vectors)):
                        if i == j:
                            continue

                        euclidean_matrix[i, j] = euclidean_distance(vectors[i], vectors[j])
                        #print("ss",vectors[i], vectors[j])
                        cosine_matrix[i, j] = cosine_similarity(vectors[i], vectors[j])
                        #pearson_matrix[i, j] = pearson_correlation(vectors[i], vectors[j])

                #print("euclidean_matrix",euclidean_matrix[0][1])
                value1 = euclidean_matrix[0][1]
                list1.append(value1)
                value2 = cosine_matrix[0][1]
                list2.append(value2)

                if dtw_value <= 18384.786138753392:
                    dtw_panduan = 1
                    dtw_tong += 1
                if dtw_value >= 18384.786138753392:
                    dtw_panduan = 0
                    dtw_fei += 1
                if value1 <= 147.75073231228194:
                    euclidean_panduan = 1
                    tong += 1
                if value1 >= 147.75073231228194:
                    euclidean_panduan = 0
                    fei += 1
                if value2 <= 0.9185526878786084:
                    cosine_panduan = 1
                    tong1 += 1
                if value2 >= 0.9185526878786084:
                    cosine_panduan = 0
                    fei1 += 1
                total = dtw_panduan + euclidean_panduan + cosine_panduan
                # 新增权重
                weight_total = 0.0805 * dtw_panduan + 0.560 * euclidean_panduan + 0.3589 * cosine_panduan
                if total >= 2 :
                    total_tong += 1
                else:
                    total_fei += 1

                if weight_total >= 0.5:
                    weight_total_tong += 1
                else:
                    weight_total_fei += 1


            #同沟
            #print("数据格式为：dtw同沟概率、dtw不同沟概率、欧式同沟概率、欧式不同沟概率、余弦同沟概率、余弦不同沟概率、总同沟概率、总不同沟概率")
            date0 = [dtw_tong,dtw_fei,tong,fei,tong1,fei1,total_tong,total_fei,weight_total_tong,weight_total_fei]
            total_list.append(date0)

            if jj == 0:

                nn_list1.append(list1)
                nn_list2.append(list2)
                nn_list3.append(list3)
        # N-TG-number.json不同沟精准度文件；TG-number.json同沟精准度文件
        wdata = {'value': total_list}
        # 将字典保存为 JSON 文件
        with open('N-TG-number.json', 'w') as f:
            json.dump(wdata, f)

    # 创建一个包含该值的字典
    data1 = {'value': list1}
    # 将字典保存为 JSON 文件
    with open('N-TG-euclidean.json', 'w') as f1:
        json.dump(data1, f1)
    # print("N-TG-cosine_matrix", cosine_matrix[0][1])

    # 创建一个包含该值的字典
    data2 = {'value': list2}
    # 将字典保存为 JSON 文件
    with open('N-TG-cosine.json', 'w') as f2:
        json.dump(data2, f2)

    # 创建一个包含该值的字典
    data3 = {'value': list3}
    # 将字典保存为 JSON 文件
    with open('N-TG-dtw.json', 'w') as f3:
        json.dump(data3, f3)
    print("不同沟结束")

if __name__ == '__main__':

    # tg_folder_path = 'D:/tonggou/Co-trench-selected'
    # N_tg_folder_path = 'D:/tonggou/Non-co-trench-selected'
    tg_folder_path = r"C:\Co-route-DATA\Co-trench\烽火\对找到的同沟数据进行补充\final_generated_pairs\singal"
    N_tg_folder_path = r"C:\Co-route-DATA\Co-trench\烽火\对找到的不同沟数据进行补充\final\processed_files"
    tongG(tg_folder_path)
    N_tongG(N_tg_folder_path)