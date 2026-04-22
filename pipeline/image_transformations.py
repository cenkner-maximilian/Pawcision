import os
from PIL import Image
from skimage.feature import hog
from skimage import exposure
import numpy as np
import logging as lg
lg.basicConfig(level=lg.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
size = (128, 128)

X_cats = []
X_dogs = []
y_dogs = []
y_cats = []
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
for i in os.listdir(os.path.join(BASE_DIR, "../dataset/cats/")):
        img = Image.open(os.path.abspath(os.path.join(BASE_DIR, f"../dataset/cats/{i}"))).convert('L').resize(size)
        img = np.array(img)
        img = (img - img.min()) / (img.max() - img.min())
        img = exposure.equalize_hist(img)
        features = hog(img, orientations=9, pixels_per_cell=(6, 6), cells_per_block=(2, 2), feature_vector=True)
        X_cats.append(features)
X_cats = np.array(X_cats)
lg.info("X_cats 2D array created")

for i in os.listdir(os.path.join(BASE_DIR, "../dataset/dogs/")):
    img = Image.open(os.path.abspath(os.path.join(BASE_DIR, f"../dataset/dogs/{i}"))).convert('L').resize(size)
    img = np.array(img)
    img = (img - img.min()) / (img.max() - img.min())
    img = exposure.equalize_hist(img)
    features = hog(img, orientations=9, pixels_per_cell=(6, 6), cells_per_block=(2, 2), feature_vector=True)
    X_dogs.append(features)
X_dogs = np.array(X_dogs)
lg.info("X_dogs 2D array created")

for i in range(len(X_dogs)):
    y_dogs.append(1)

for i in range(len(X_cats)):
    y_cats.append(0)

y = y_dogs + y_cats
X = np.array(np.concatenate((X_dogs, X_cats)))
data = np.column_stack((X, y))
lg.info("data preprocessing finalized")
np.random.shuffle(data)
lg.info("data shuffled")

X, y = data[:, [i for i in range(np.size(X, 1))]], data[:, np.size(X, 1)]
lg.info("data splitted")