#coding = UTF-8
import sys
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn import svm, preprocessing
from sklearn.decomposition import PCA
from get_das_data import get_das_data
from sklearn.metrics import confusion_matrix, accuracy_score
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

sys.stdout = Logger('SVM-KNN-RF-NC-result-pca-112.log', sys.stdout)

rootpath = '/home/honghaoyan/DavidKing/Phi-OTDR_dataset_and_codes/das_data'
train_rootpath = rootpath+'/train'
train_labelpath = rootpath+'/train/label.txt'
test_rootpath = rootpath+'/test'
test_labelpath = rootpath+'/test/label.txt'
start_train = datetime.datetime.now()
def apply_pca(data, n_components):
    minMaxScaler = preprocessing.MinMaxScaler()
    standardized_data = minMaxScaler.fit_transform(data)

    pca = PCA(n_components=n_components)
    pca.fit(standardized_data)

    principal_components = pca.transform(standardized_data)

    return principal_components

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

# Get data
X_train, y_train = get_das_data(train_rootpath, train_labelpath)
X_test, y_test = get_das_data(test_rootpath, test_labelpath)

# Combine X_train and X_test
combined_data = np.concatenate((X_train, X_test), axis=0)

# PCA for dimensionality reduction
n_components = 112
pca_result = apply_pca(combined_data, n_components)

# Split into training and test sets
X_train_pca = pca_result[:len(X_train)]
X_test_pca = pca_result[len(X_train):]

# Feature data with labels
pre_y_test = y_test[:, np.newaxis]
feature_data_pca = np.concatenate((X_test_pca, pre_y_test), axis=1)
np.savetxt('pca112_feature_data.csv', feature_data_pca, delimiter=',')

# Train and evaluate models
#
# SVM
svm_model = svm.SVC(C=1.0, cache_size=200, class_weight=None, coef0=0.0,
                    decision_function_shape='ovo', degree=3, gamma='auto', kernel='rbf',
                    max_iter=-1, probability=False, random_state=None, shrinking=True,
                    tol=0.001, verbose=False)
train_matrix_svm, test_matrix_svm, train_acc_svm, test_acc_svm = train_evaluate_model(
    svm_model, X_train_pca, X_test_pca, y_train, y_test, 'SVM'
)

# Random Forest
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
train_matrix_rf, test_matrix_rf, train_acc_rf, test_acc_rf = train_evaluate_model(
    rf_model, X_train_pca, X_test_pca, y_train, y_test, 'RandomForest'
)
#
# K-Nearest Neighbors (KNN)
knn_model = KNeighborsClassifier(n_neighbors=5)
train_matrix_knn, test_matrix_knn, train_acc_knn, test_acc_knn = train_evaluate_model(
    knn_model, X_train_pca, X_test_pca, y_train, y_test, 'KNN'
)
#
# Naive Bayes
nb_model = GaussianNB()
train_matrix_nb, test_matrix_nb, train_acc_nb, test_acc_nb = train_evaluate_model(
    nb_model, X_train_pca, X_test_pca, y_train, y_test, 'NaiveBayes'
)

end_train = datetime.datetime.now()
print('Training time is ', end_train - start_train)


# Plot Confusion Matrix
def plot_confusion_matrix(matrix, model_name):
    fig = plt.figure()
    ax = fig.add_subplot(111)
    df = pd.DataFrame(matrix)
    f1 = fm.FontProperties('Times New Roman', size=15)
    sns.heatmap(df, fmt='g', annot=True,
                annot_kws={'size': 10},
                xticklabels=['1', '2', '3', '4', '5', '6'],
                yticklabels=['1', '2', '3', '4', '5', '6'],
                cmap='Blues')
    ax.set_xlabel('Predicted label', fontproperties=f1)  # x轴
    ax.set_ylabel('True label', fontproperties=f1)  # y轴
    plt.title(f'Confusion Matrix - {model_name}')
    plt.savefig(f'./confusion_matrix_{model_name}.jpg')
    plt.show()


# Plot Confusion Matrix for SVM
plot_confusion_matrix(test_matrix_svm, 'SVM')

# Plot Confusion Matrix for Random Forest
plot_confusion_matrix(test_matrix_rf, 'RandomForest')

# # Plot Confusion Matrix for KNN
plot_confusion_matrix(test_matrix_knn, 'KNN')
#
# # Plot Confusion Matrix for Naive Bayes
plot_confusion_matrix(test_matrix_nb, 'NaiveBayes')