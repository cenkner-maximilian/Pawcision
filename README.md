<a href="https://pawcision.onrender.com"><img src="pipeline/static/brand/logo-full.png"></a>
<hr>

<h1><a href="https://pawcision.onrender.com">PAWCISION | Precise Recognition</a></h1>
<p>🇸🇰<a href="README-sk.md">Slovenský preklad (dokumentácia)</a></p>
<h2>Abstract</h2>
<p>Pawcision is an educational project comprising of Support Vector Classifier ML model trained on <a href="#dataset">2000 images of dogs & cats</a> and its deployment <a href="https://www.pawcision.onrender.com">here</a>. The aim of the whole project is to give users user-friendly platform to interact with an image recognition model which recognizes whether an image contains a dog or a cat. The model is deployed via Flask on Render.</p>

<p>For full research code, see main-2.ipynb.</p>
<h2>Main Project Points</h2>
<ul>
  <li>Dataset, Data Cleaning & Preprocessing</li>
  <li>Base Model: Training & evaluation</li>
  <li>Utilizing GridSearchCV to find ideal Hyperparameters</li>
  <li>Model Pipelines</li>
  <li>Deployment</li>
  <li>Final Words</li>
</ul>

<h2>1 | Dataset, Data Cleaning & Preprocessing</h2>
<h3>Dataset specifics</h3>
<p>One of the most crucial parts of any machine learning or data analysis project is choosing the right data for the job. I chose a dataset <a href="https://huggingface.co/datasets/AlvaroVasquezAI/Animal_Image_Classification_Dataset">AlvaroVasquezAI/Animal_Image_Classification_Dataset</a>, consisting of 3000 images in total, divided into:</p>
<ul>
  <li>1000 images of dogs</li>
  <li>1000 images of cats</li>
  <li>1000 images of snakes</li>
</ul>

<h3>Data loading & preprocessing</h3>
<p>After I loaded the dataset in my IDE, I decided to drop all images of snakes, because these were irrelevant for my project scope. I also visualized some images and analyzed their dimensions, which turned out to be 256x256 for all images. In my best attempt, I decided to follow these preprocessing steps for every image:</p>
<ul>
  <li>Resize all images to 128x128 pixels (for dimensionality reduction)</li>
  <li>Normalize Image (Min-Max Normalization)</li>
  <li>Heighten contrast using Histogram Equalization</li>
  <li>Extract important features using Histogram of Oriented Gradients (HOG)</li>
</ul>

<p>I chose HOG as a feature extractor because in my previous experiments, raw pixels turned into tabular data weren't enough for the model to classify correctly in at least 70% of cases.</p>
<br>
<img width="638" height="421" alt="image" src="https://github.com/user-attachments/assets/0ba87a1d-6710-493b-8a02-bce8a80b23b3" />
<p><i>Fig. 1 | Shown above is one preprocessed image with HOG representation for humans - The model sees the data differently. (HOG extracts edges of objects in images).</i></p>

<p>Preprocessed Images were saved as arrays in 2D matrices and joined together. Together, the joined matrix had 2000 rows, where every row was a single image, and every column was a specific modified HOG feature of the image (modified pixel, If you prefer).</p>
<br>
<img width="1105" height="622" alt="Screenshot 2026-04-22 at 7 26 30 PM" src="https://github.com/user-attachments/assets/5880c49f-08ea-47fc-abb9-7e8f438d728d" />
<p><i>Fig. 2 | X_dogs 2D matrix, consisting of 1000 rows (1000 modified dog images) and 14400 columns (modified pixels)</i></p>

<h3>Train-Test-Split</h3>
<p>Before any further actions were made on the now-tabular-data, I've split the data into training and testing in the 0.66:0.33 ratio, respectively.</p>
<br>
<img width="715" height="118" alt="Screenshot 2026-04-22 at 7 30 28 PM" src="https://github.com/user-attachments/assets/5a8da3ee-6371-4256-ae78-1670146c5b7c" />
<p><i>Fig. 3 | Train-test-split code</i></p>


<h3>Scaling & PCA</h3>
<p>After splitting the data, I realized that the dataset is dimensionally too complex to be used in any model training - important datapoints could easily be extracted and used with improved performance. For this data extraction, I used PCA and Scaled the data before implementing it. The result was a dataset consisting of ~1000 columns while retaining 97% of the information. The PCA has effectively removed unimportant parts of images.</p>

<img width="1099" height="624" alt="Screenshot 2026-04-22 at 7 38 13 PM" src="https://github.com/user-attachments/assets/ef3e107f-52de-465f-821a-ca005eac0336" />
<p><i>Fig. 4 | Testing dataset with 1134 columns retained</i></p>

<h2> 2 | Base Model: Training & evaluation</h2>
<p>After Data preprocessing and splitting, I decided to use an SVM for classification. I firstly trained a base model with parameters I thought would suit it the best, given what data I've had. The results are below.</p>
<table border="1" cellpadding="8" cellspacing="0">
    <thead>
        <tr>
            <th>Class</th>
            <th>Precision</th>
            <th>Recall</th>
            <th>F1-Score</th>
            <th>Support</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>cat</td>
            <td>0.76</td>
            <td>0.52</td>
            <td>0.62</td>
            <td>330</td>
        </tr>
        <tr>
            <td>dog</td>
            <td>0.64</td>
            <td>0.83</td>
            <td>0.72</td>
            <td>330</td>
        </tr>
        <tr>
            <td><strong>Accuracy</strong></td>
            <td colspan="3">0.68</td>
            <td>660</td>
        </tr>
        <tr>
            <td><strong>Macro Avg</strong></td>
            <td>0.70</td>
            <td>0.68</td>
            <td>0.67</td>
            <td>660</td>
        </tr>
        <tr>
            <td><strong>Weighted Avg</strong></td>
            <td>0.70</td>
            <td>0.68</td>
            <td>0.67</td>
            <td>660</td>
        </tr>
    </tbody>
</table>

<p><i>Fig. 5 | Classification Report #1, base model training.</i></p>

<p>From the results above, I have concluded that It is necessary to adjust model hyperparameters, like C, gamma and also class weights. In this state, the model classified dogs more often, even if a provided image was a cat. This is why i adjusted class weights - the model would get more punished if it misclassified that an image was a dog.</p>

<h2>3 | Utilizing GridSearchCV to find ideal Hyperparameters</h2>
<p>I have used GridSearchCV to find ideal hyperparameters out of provided ones in the Grid config. My GridSearchCV config looked like this:</p>
<ul>
    <li><strong>Model:</strong> SVC (random_state=1)</li>
    <li><strong>Cross-Validation (cv):</strong> 5-fold</li>
    <li><strong>Refit:</strong> True</li>
    <li><strong>Scoring Metric:</strong> balanced_accuracy</li>
    <li><strong>Parameter Grid:</strong>
        <ul>
            <li><strong>kernel:</strong>
                <ul>
                    <li>linear</li>
                    <li>rbf</li>
                    <li>sigmoid</li>
                </ul>
            </li>
            <li><strong>gamma:</strong>
                <ul>
                    <li>auto</li>
                    <li>scale</li>
                </ul>
            </li>
            <li><strong>class_weight:</strong>
                <ul>
                    <li>{0: 2, 1: 1}</li>
                    <li>{0: 3, 1: 1}</li>
                    <li>{0: 4, 1: 1}</li>
                </ul>
            </li>
            <li><strong>C:</strong>
                <ul>
                    <li>0.1</li>
                    <li>1</li>
                    <li>5</li>
                    <li>10</li>
                </ul>
            </li>
        </ul>
    </li>
</ul>

<p><i>Find out more about SVM hyperparameters like C, gamma and kernel <a href="https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html">here</a>.</i></p>

<h3>GridSearchCV Configuration</h3>
<p>By using Grid above, I've found the ideal hyperparameters: <strong>C=1, class_weight={0: 4, 1: 1}, gamma='scale', kernel='rbf'</strong></p>

<table border="1" cellpadding="8" cellspacing="0">
    <thead>
        <tr>
            <th>Class</th>
            <th>Precision</th>
            <th>Recall</th>
            <th>F1-Score</th>
            <th>Support</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>0.0</td>
            <td>0.76</td>
            <td>0.70</td>
            <td>0.73</td>
            <td>330</td>
        </tr>
        <tr>
            <td>1.0</td>
            <td>0.72</td>
            <td>0.78</td>
            <td>0.75</td>
            <td>330</td>
        </tr>
        <tr>
            <td><strong>Accuracy</strong></td>
            <td colspan="3">0.74</td>
            <td>660</td>
        </tr>
        <tr>
            <td><strong>Macro Avg</strong></td>
            <td>0.74</td>
            <td>0.74</td>
            <td>0.74</td>
            <td>660</td>
        </tr>
        <tr>
            <td><strong>Weighted Avg</strong></td>
            <td>0.74</td>
            <td>0.74</td>
            <td>0.74</td>
            <td>660</td>
        </tr>
    </tbody>
</table>
<p><i>Fig. 6 | Classification Report #2, advanced model training.</i></p>

<h3>Advanced Training Results</h3>
<p>The model above scored an average of ~70%. Even though the GridSearchCV search process was not straightforward, I managed to reduce misclassifications. After this success, the next step was putting data & ML pipelines together and finally, deployment.</p>

<h2>Pipeline construction</h2>
<p>In this section of my project, I divided and copied data into separate files in the folder pipelines inside my root directory. The final directory arrangement with notes is below:</p>
<ul>
  <li><b>pawcision</b> <i>(root)</i>
    <ul>
      <li><b>dataset</b> <i>(stores data in raw .jpg form)</i>
        <ul>
          <li><b>cats</b></li>
          <li><b>dogs</b></li>
        </ul>
      </li>
      <li><b>models</b> <i>(Exported models in packages, important later)</i>
        <ul>
          <li><b>pawcision_v1.pkl</b></li>
          <li><b>pawcision_v1-1.pkl</b></li>
        </ul>
      </li>
      <li><b>pipeline</b> <i>(Holds the whole training & recognition pipeline + flask app (important later))</i>
        <ul>
          <li><b>static</b></li>
          <li><b>temp_storage</b></li>
          <li><b>flask_app.py</b></li>
          <li><b>image_transformations.py</b></li>
          <li><b>model_creation.py</b></li>
          <li><b>predict.py</b></li>
          <li><b>train_test_split.py</b></li>
        </ul>
      </li>
      <li><b>templates</b> <i>(Holds the HTML style of the web app)</i>
        <ul>
          <li><b>index.html</b></li>
        </ul>
      </li>
      <li><b>research</b> <i>(Holds the initial research with notes)</i>
        <ul>
          <li><b>main.ipynb</b></li>
          <li><b>main-2.ipynb</b></li>
        </ul>
      </li>
      <li><b>.gitattributes</b> <i>(GitHub LFS for model files)</i></li> 
      <li><b>requirements.txt</b> <i>(Required imports - important for Render deployment)</i></li>
      <li><b>runtime.txt</b> <i>(Python version)</i></li>
    </ul>
  </li>
</ul>

<h3>Model Pipelines</h3>
<p>In the pipeline part, I divided data from main-2.ipynb, where my initial research for this project resided, to files based on what I've done in the code snippets.</p>
<ul>
  <li><b>image_transformations.py</b> | Initial data loading and its transformation into tabular data</li>
  <li><b>train_test_split.py</b> | Tabular data division into train/test split</li>
  <li><b>model_creation.py | Creation and save of model Pipeline inside the /model/ folder</b></li>
  <li><b>prediction.py</b> | Handles image loading, preproceessing, feature extraction and prediction</li>
</ul>

<h3>Deployment</h3>
<p>The goal of deployment in this project was to create a user-friendly interactive Web App prototype deployed in a free service online. Through this web app, users could interact with the model in a more simplified way. I decided to deploy my model pipeline via Flask on hosting service called Render for free.</p>

<h2>Final Words</h2>
<p>Project Pawcision is an educational project aimed to elevate my skills. Through this project, I have gained hands-on experience not only with dealing with larger datasets and high feature complexity, but I have also learned how to connect the model (backend) to the UI (frontend).</p>

<p><i>Project <a href="https://pawcision.onrender.com">Pawcision</a></i></p>
