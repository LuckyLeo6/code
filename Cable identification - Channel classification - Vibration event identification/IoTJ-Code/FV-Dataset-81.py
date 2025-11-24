#coding = UTF-8
import sys
class Logger(object):
    def __init__(self, filename='default.log', stream=sys.stdout):
        self.terminal = stream
        self.log = open(filename, 'w')

    def write(self, message):
        self.terminal.write(message)
        self.log.write(message)

    def flush(self):
        pass
# sys.stdout = Logger('das_fea_tsf_Dataset_transform.log', sys.stdout)
# sys.stdout = Logger('trench_fea_tsf_Dataset_transform.log', sys.stdout)
sys.stdout = Logger('qujing_cable_fea_tsf_Dataset_transform.log', sys.stdout)
import datetime
from sklearn import svm, preprocessing
from get_das_data_FEA_TSF import get_das_data_FEA_TSF
from get_fiber_data_FEA_TSF import get_fiber_data_FEA_TSF
from sklearn.impute import SimpleImputer
from sklearn.metrics import confusion_matrix
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import pandas as pd
import seaborn as sns
# rootpath = '/home/honghaoyan/DavidKing/Phi-OTDR_dataset_and_codes/das_data'
# rootpath = '/home/honghaoyan/DavidKing/cable_trench_virbation_classification/trench_data_with_label'
rootpath = '/home/honghaoyan/DavidKing/co-cable_recognition/0520_test_data_with_label'
train_rootpath = rootpath+'/train'
train_labelpath = rootpath+'/train/label.txt'
test_rootpath = rootpath+'/test'
test_labelpath = rootpath+'/test/label.txt'

start_train = datetime.datetime.now()

# X_train, y_train = get_das_data_FEA_TSF(train_rootpath, train_labelpath)
# X_test, y_test = get_das_data_FEA_TSF(test_rootpath, test_labelpath)

X_train, y_train = get_fiber_data_FEA_TSF(train_rootpath, train_labelpath)
X_test, y_test = get_fiber_data_FEA_TSF(test_rootpath, test_labelpath)

# 在使用训练数据之前处理 NaN 值
imputer = SimpleImputer(strategy='most_frequent')  # 或 'median'、'most_frequent'，mean 具体根据需求选择
X_train = imputer.fit_transform(X_train)
# 对测试数据进行相同的处理
X_test = imputer.transform(X_test)

# 在使用 FEA_TSF 生成 rawdata_sample_feature_list 之后检查 NaN 值
print("Number of NaN values in train_feature_list:", np.isnan(X_train).sum())
print("Number of NaN values in test_feature_list:", np.isnan(X_test).sum())

pre_y_train = y_train[:, np.newaxis]
pre_y_test = y_test[:, np.newaxis]

minMaxScaler = preprocessing.MinMaxScaler()
trainingData = minMaxScaler.fit_transform(X_train)
testData = minMaxScaler.fit_transform(X_test)

train_feature_data = np.concatenate((trainingData, pre_y_train), axis=1)
test_feature_data = np.concatenate((testData, pre_y_test), axis=1)

# np.savetxt('./das_data_fea/train_fea_tsf_data.csv', train_feature_data, delimiter=',')
# print('Train Dataset transformed successful')
# np.savetxt('./das_data_fea/tset_fea_tsf_data.csv', test_feature_data, delimiter=',')
# print('Test Dataset transformed successful')

# np.savetxt('./trench_data_fea/train_fea_tsf_data.csv', train_feature_data, delimiter=',')
# print('Train Dataset transformed successful')
# np.savetxt('./trench_data_fea/tset_fea_tsf_data.csv', test_feature_data, delimiter=',')
# print('Test Dataset transformed successful')

np.savetxt('./qujing_cable_data_fea/train_fea_tsf_data.csv', train_feature_data, delimiter=',')
print('Train Dataset transformed successful')
np.savetxt('./qujing_cable_data_fea/tset_fea_tsf_data.csv', test_feature_data, delimiter=',')
print('Test Dataset transformed successful')

end_train = datetime.datetime.now()

print('Transforming time is ', end_train - start_train)