import os
import joblib as jb
import numpy as np
from PIL import Image
from skimage import exposure
from skimage.feature import hog
from pillow_heif import register_heif_opener

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = jb.load(os.path.join(BASE_DIR, "../models/pawcision_v1-1.pkl"))
register_heif_opener()
def recognize(path):
    features_transformed = []
    size = (128, 128)
    img = Image.open(os.path.abspath(path)).convert('L').resize(size)
    img = np.array(img)
    img = (img - img.min()) / (img.max() - img.min())
    img = exposure.equalize_hist(img)
    features = hog(img, orientations=9, pixels_per_cell=(6, 6), cells_per_block=(2, 2), feature_vector=True)
    features_transformed.append(features)
    return model.predict(features_transformed)[0]