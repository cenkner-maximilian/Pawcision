import os
import joblib
from sklearn.metrics import classification_report
from sklearn.model_selection import GridSearchCV
from train_test_split import X_train, y_train, X_test, y_test
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
import logging as lg
lg.basicConfig(level=lg.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#Pipeline Creation
pipeline = Pipeline([('scaler', StandardScaler()), ("pca", PCA(n_components=0.97)), ("model", SVC(random_state=1, C=1, class_weight={0: 4, 1: 1}, gamma='scale', kernel='rbf'))])
lg.info("Pipeline created")
pipeline.fit(X_train, y_train)
lg.info("Model fitted")

filename= "pawcision_v1-1.pkl"
#Model Creation
#joblib.dump(pipeline, filename=filename)
lg.info(f"Model saved as 'pawcision_v1.pkl'. \nCLASSIFICATION REPORT: \n{classification_report(y_test, pipeline.predict(X_test))}")