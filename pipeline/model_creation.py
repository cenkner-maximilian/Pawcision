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
pipeline = Pipeline([('scaler', StandardScaler()), ("pca", PCA(n_components=0.97)), ("model", SVC(random_state=1, C= 0.5, gamma='scale', kernel='sigmoid'))])
lg.info("Pipeline created")
pipeline.fit(X_train, y_train)
lg.info("Model fitted")

#Model Creation
joblib.dump(pipeline, filename="pawcision_v1.pkl")
lg.info(f"Model saved as 'pawcision_v1.pkl'. Model score is {pipeline.score(X_test, y_test)}")