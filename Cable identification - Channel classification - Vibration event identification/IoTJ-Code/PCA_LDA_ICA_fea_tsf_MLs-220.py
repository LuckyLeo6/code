#coding = UTF-8
import sys
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn import svm, preprocessing
from sklearn.decomposition import PCA, FastICA, KernelPCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from get_das_data_FEA_TSF import get_das_data_FEA_TSF
# from get_fiber_data_FEA_TSF import get_fiber_data_FEA_TSF
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.impute import SimpleImputer
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import pandas as pd
import seaborn as sns
import datetime

class Logger(object):
    def __init__(self, filename='default.log', stream=sys.stdout):
        self.terminal = stream
        self.log = open(filename, 'w')

    def write(self, message):
        self.terminal.write(message)
        self.log.write(message)

    def flush(self):
        pass

sys.stdout = Logger('pca64_lda5_ica64_fea_tsf_das_result.log', sys.stdout)

rootpath = '/home/honghaoyan/DavidKing/Phi-OTDR_dataset_and_codes/das_data'
train_rootpath = rootpath+'/train'
train_labelpath = rootpath+'/train/label.txt'
test_rootpath = rootpath+'/test'
test_labelpath = rootpath+'/test/label.txt'

def apply_pca(data, n_components):
    minMaxScaler = preprocessing.MinMaxScaler()
    standardized_data = minMaxScaler.fit_transform(data)

    pca = PCA(n_components=n_components)
    pca.fit(standardized_data)

    principal_components = pca.transform(standardized_data)

    return principal_components

def apply_lda(data, labels, n_components):
    lda = LDA(n_components=n_components)
    lda_result = lda.fit_transform(data, labels)
    return lda_result

def apply_ica(data, n_components):
    ica = FastICA(n_components=n_components)
    ica_result = ica.fit_transform(data)
    return ica_result


def train_evaluate_model(model, trainingData, testData, y_train, y_test, model_name):
    # Train the model
    model.fit(trainingData, y_train)

    # Predictions on training set
    train_result = model.predict(trainingData)

    # Predictions on test set
    test_result = model.predict(testData)

    # Confusion matrix
    train_matrix = confusion_matrix(y_train, train_result)
    test_matrix = confusion_matrix(y_test, test_result)

    # Save confusion matrices to CSV files
    np.savetxt(f'train_matrix_{model_name}.csv', train_matrix, delimiter=',', fmt='%d')
    np.savetxt(f'test_matrix_{model_name}.csv', test_matrix, delimiter=',', fmt='%d')

    # Print confusion matrix
    print(f'Training Confusion Matrix ({model_name}):\n', train_matrix)
    print(f'Test Confusion Matrix ({model_name}):\n', test_matrix)

    # Accuracy
    train_acc = accuracy_score(y_train, train_result)
    test_acc = accuracy_score(y_test, test_result)
    print(f'Training Accuracy ({model_name}): {train_acc:.3f}')
    print(f'Test Accuracy ({model_name}): {test_acc:.3f}')

    return train_matrix, test_matrix, train_acc, test_acc


# Train and evaluate models
start_train = datetime.datetime.now()

# Get data
X_train, y_train = get_das_data_FEA_TSF(train_rootpath, train_labelpath)
X_test, y_test = get_das_data_FEA_TSF(test_rootpath, test_labelpath)

# 在使用训练数据之前处理 NaN 值
imputer = SimpleImputer(strategy='most_frequent')  # 或 'mean'，具体根据需求选择
X_train = imputer.fit_transform(X_train)

# Combine X_train and X_test
combined_data = np.concatenate((X_train, X_test), axis=0)

# PCA for dimensionality reduction
n_components_pca = 64
pca_result = apply_pca(combined_data, n_components_pca)

# Split into training and test sets
X_train_pca = pca_result[:len(X_train)]
X_test_pca = pca_result[len(X_train):]

# LDA for dimensionality reduction
n_components_lda = 5
X_train_lda = apply_lda(X_train, y_train, n_components_lda)

# ICA for dimensionality reduction
n_components_ica = 64
ica_result = apply_ica(combined_data, n_components_ica)

# Split into training and test sets
X_train_ica = ica_result[:len(X_train)]
X_test_ica = ica_result[len(X_train):]

# # Feature data with labels
# pre_y_test = y_test[:, np.newaxis]
# feature_data_pca = np.concatenate((X_test_pca, pre_y_test), axis=1)
# np.savetxt('pca_feature_data.csv', feature_data_pca, delimiter=',')

# SVM with PCA
svm_model_pca = svm.SVC(C=1.0, cache_size=200, class_weight=None, coef0=0.0,
                    decision_function_shape='ovo', degree=3, gamma='auto', kernel='rbf',
                    max_iter=-1, probability=False, random_state=None, shrinking=True,
                    tol=0.001, verbose=False)
train_matrix_svm_pca, test_matrix_svm_pca, train_acc_svm_pca, test_acc_svm_pca = train_evaluate_model(
    svm_model_pca, X_train_pca, X_test_pca, y_train, y_test, 'SVM with PCA'
)

# SVM with LDA
svm_model_lda = svm.SVC(C=1.0, cache_size=200, class_weight=None, coef0=0.0,
                    decision_function_shape='ovo', degree=3, gamma='auto', kernel='rbf',
                    max_iter=-1, probability=False, random_state=None, shrinking=True,
                    tol=0.001, verbose=False)
train_matrix_svm_lda, test_matrix_svm_lda, train_acc_svm_lda, test_acc_svm_lda = train_evaluate_model(
    svm_model_lda, X_train_lda, apply_lda(X_test, y_test, n_components_lda), y_train, y_test, 'SVM with LDA'
)

# SVM with ICA
svm_model_ica = svm.SVC(C=1.0, cache_size=200, class_weight=None, coef0=0.0,
                    decision_function_shape='ovo', degree=3, gamma='auto', kernel='rbf',
                    max_iter=-1, probability=False, random_state=None, shrinking=True,
                    tol=0.001, verbose=False)
train_matrix_svm_ica, test_matrix_svm_ica, train_acc_svm_ica, test_acc_svm_ica = train_evaluate_model(
    svm_model_ica, X_train_ica, X_test_ica, y_train, y_test, 'SVM with ICA'
)


# Random Forest with PCA
rf_model_pca = RandomForestClassifier(n_estimators=100, random_state=42)
train_matrix_pca_rf, test_matrix_pca_rf, train_acc_pca_rf, test_acc_pca_rf = train_evaluate_model(
    rf_model_pca, X_train_pca, X_test_pca, y_train, y_test, 'RandomForest with PCA'
)

# Random Forest with LDA
rf_model_lda = RandomForestClassifier(n_estimators=100, random_state=42)
train_matrix_rf_lda, test_matrix_rf_lda, train_acc_rf_lda, test_acc_rf_lda = train_evaluate_model(
    rf_model_lda, X_train_lda, apply_lda(X_test, y_test, n_components_lda), y_train, y_test, 'RandomForest with LDA'
)

# Random Forest with ICA
rf_model_ica = RandomForestClassifier(n_estimators=100, random_state=42)
train_matrix_rf_ica, test_matrix_rf_ica, train_acc_rf_ica, test_acc_rf_ica = train_evaluate_model(
    rf_model_ica, X_train_ica, X_test_ica, y_train, y_test, 'Random Forest with ICA'
)


# KNN with PCA
knn_model_pca = KNeighborsClassifier(n_neighbors=5)
train_matrix_knn_pca, test_matrix_knn_pca, train_acc_knn_pca, test_acc_knn_pca = train_evaluate_model(
    knn_model_pca, X_train_pca, X_test_pca, y_train, y_test, 'KNN with PCA'
)

# KNN with LDA
knn_model_lda = KNeighborsClassifier(n_neighbors=5)
train_matrix_knn_lda, test_matrix_knn_lda, train_acc_knn_lda, test_acc_knn_lda = train_evaluate_model(
    knn_model_lda, X_train_lda, apply_lda(X_test, y_test, n_components_lda), y_train, y_test, 'KNN with LDA'
)

# KNN with ICA
knn_model_ica = KNeighborsClassifier(n_neighbors=5)
train_matrix_knn_ica, test_matrix_knn_ica, train_acc_knn_ica, test_acc_knn_ica = train_evaluate_model(
    knn_model_ica, X_train_ica, X_test_ica, y_train, y_test, 'KNN with ICA'
)



# Naive Bayes with PCA
nb_model_pca = GaussianNB()
train_matrix_nb_pca, test_matrix_nb_pca, train_acc_nb_pca, test_acc_nb_pca = train_evaluate_model(
    nb_model_pca, X_train_pca, X_test_pca, y_train, y_test, 'NaiveBayes with PCA'
)

# Naive Bayes with LDA
nb_model_lda = GaussianNB()
train_matrix_nb_lda, test_matrix_nb_lda, train_acc_nb_lda, test_acc_nb_lda = train_evaluate_model(
    nb_model_lda, X_train_lda, apply_lda(X_test, y_test, n_components_lda), y_train, y_test, 'NaiveBayes with LDA'
)

# Naive Bayes with ICA
nb_model_ica = GaussianNB()
train_matrix_nb_ica, test_matrix_nb_ica, train_acc_nb_ica, test_acc_nb_ica = train_evaluate_model(
    nb_model_ica, X_train_ica, X_test_ica, y_train, y_test, 'NaiveBayes with ICA'
)


end_train = datetime.datetime.now()

print('Training time is ', end_train - start_train)