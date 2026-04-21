import joblib
from train_test_split import X_train, y_train, X_test, y_test
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
import logging as lg
lg.basicConfig(level=lg.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

#Pipeline Creation
pipeline = Pipeline([('scaler', StandardScaler()), ("pca", PCA(n_components=0.97)), ("model", SVC(C=0.1, gamma='scale', kernel='sigmoid'))])
pipeline.fit(X_train, y_train)
lg.info("Model trained")

#Model Creation
joblib.dump(pipeline, "/models/animanion_v1.pkl")
lg.info(f"Model saved at models/ as 'animanion_v1.pkl'. Model score is {pipeline.score(X_test, y_test)}")