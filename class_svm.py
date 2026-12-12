import csv

from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score
from sklearn.datasets import make_classification
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

class svm_claffification():
    feature=[]
    labels=[]
    disp=None
    def find_result(self):
        file = "training-dataset.csv"
        with (open(file) as f):
            reader = csv.DictReader(f, delimiter=',')
            for row in reader:
                t1 = row['feature']
                t2 = row['data']
                gg=[int(t1),0]
                svm_claffification.feature.append(gg)
                svm_claffification.labels.append(t2)

        # data = datasets.load_iris()
        X = svm_claffification.feature#data.data  # Features
        y = svm_claffification.labels#data.target  # Labels

        X, y = make_classification(n_samples=100, n_features=4, n_classes=2, random_state=52)
        # print(y)

        # Split the dataset into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.40, random_state=60)

        # Initialize the SVM classifier
        # kernel can be 'linear', 'poly', 'rbf', or 'sigmoid'
        svm_classifier = SVC(kernel='rbf', C=1.0, gamma='scale')  # Default: RBF kernel

        # Train the classifier on the training data
        svm_classifier.fit(X_train, y_train)

        # Make predictions on the test data
        y_pred = svm_classifier.predict(X_test)

        # Evaluate the model
        # print("Accuracy:", accuracy_score(y_test, y_pred))
        # print("\nClassification Report:\n", classification_report(y_test, y_pred))
        cm = confusion_matrix(y_test, y_pred)

        # Display confusion matrix
        # print("Confusion Matrix:\n", cm)

        # Visualize confusion matrix
        svm_claffification.disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=[0,1])
        # import matplotlib.pyplot as plt
        # disp.plot(cmap=plt.cm.Blues)
        # plt.xticks(rotation=90)
        # plt.title("Confusion Matrix")
        # plt.show()
        return accuracy_score(y_test, y_pred)
    def show_matrix(self):
        import matplotlib.pyplot as plt
        svm_claffification.disp.plot(cmap=plt.cm.Blues)
        plt.xticks(rotation=90)
        plt.title("Confusion Matrix")
        plt.show()



# ar=svm_claffification()
# ar.find_result()