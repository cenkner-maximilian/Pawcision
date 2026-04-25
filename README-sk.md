<a href="https://pawcision.onrender.com"><img src="pipeline/static/brand/logo-full.png"></a>
<hr>

<h1><a href="https://pawcision.onrender.com">PAWCISION | Precízne rozpoznávanie</a></h1>
<p>🇬🇧<a href="README.md">English translation (documentation)</a></p>

<h2>Abstrakt</h2>
<p>Pawcision je edukačný projekt pozostávajúci z ML modelu typu Support Vector Classifier, ktorý bol natrénovaný na <a href="#dataset">2000 obrázkoch psov a mačiek</a> a následne nasadený <a href="https://www.pawcision.onrender.com">tu</a>. Cieľom projektu je poskytnúť používateľom jednoduchú platformu na interakciu s modelom rozpoznávania obrázkov, ktorý určuje, či obrázok obsahuje psa alebo mačku. Model je nasadený pomocou Flask na platforme Render.</p>

<p>Pre kompletný výskumný kód pozri main-2.ipynb.</p>

<h2>Hlavné body projektu</h2>
<ul>
  <li>Dataset, čistenie dát a preprocessing</li>
  <li>Základný model: tréning a vyhodnotenie</li>
  <li>Využitie GridSearchCV na nájdenie ideálnych hyperparametrov</li>
  <li>Pipeline</li>
  <li>Záver</li>
</ul>

<h2>1 | Dataset, čistenie dát a preprocessing</h2>

<h3>Špecifikácia datasetu</h3>
<p>Jednou z najdôležitejších častí každého projektu strojového učenia alebo dátovej analýzy je výber správnych dát. Zvolil som dataset <a href="https://huggingface.co/datasets/AlvaroVasquezAI/Animal_Image_Classification_Dataset">AlvaroVasquezAI/Animal_Image_Classification_Dataset</a>, ktorý obsahuje celkovo 3000 obrázkov rozdelených na:</p>

<ul>
  <li>1000 obrázkov psov</li>
  <li>1000 obrázkov mačiek</li>
  <li>1000 obrázkov hadov</li>
</ul>

<h3>Načítanie dát a preprocessing</h3>
<p>Po načítaní datasetu v mojom IDE som sa rozhodol odstrániť všetky obrázky hadov, pretože neboli relevantné pre rozsah projektu. Následne som vizualizoval niektoré obrázky a analyzoval ich rozmery, ktoré boli pre všetky obrázky 256x256. Pre preprocessing som zvolil nasledovné kroky:</p>

<ul>
  <li>Zmenšiť všetky obrázky na 128x128 pixelov (redukcia dimenzie)</li>
  <li>Normalizácia obrázkov (Min-Max normalizácia)</li>
  <li>Zvýšenie kontrastu pomocou histogramovej ekvalizácie</li>
  <li>Extrahovanie dôležitých príznakov pomocou Histogram of Oriented Gradients (HOG)</li>
</ul>

<p>HOG som zvolil ako extraktor príznakov, pretože v predchádzajúcich experimentoch sa ukázalo, že samotné pixely transformované do tabuľkovej formy nestačili na dosiahnutie presnosti aspoň 70%.</p>

<br>
<img width="638" height="421" alt="image" src="https://github.com/user-attachments/assets/0ba87a1d-6710-493b-8a02-bce8a80b23b3" />
<p><i>Obr. 1 | Ukážka predspracovaného obrázka s HOG reprezentáciou pre človeka – model vidí dáta odlišne (HOG extrahuje hrany objektov).</i></p>

<p>Predspracované obrázky boli uložené ako polia v 2D maticiach a následne spojené. Výsledná matica mala 2000 riadkov, kde každý riadok predstavoval jeden obrázok a každý stĺpec konkrétny HOG príznak.</p>

<br>
<img width="1105" height="622" alt="Screenshot 2026-04-22 at 7 26 30 PM" src="https://github.com/user-attachments/assets/5880c49f-08ea-47fc-abb9-7e8f438d728d" />
<p><i>Obr. 2 | 2D matica X_dogs pozostávajúca z 1000 riadkov a 14400 stĺpcov</i></p>

<h3>Rozdelenie dát (Train-Test Split)</h3>
<p>Pred ďalšími krokmi som dáta rozdelil na tréningovú a testovaciu množinu v pomere 0.66:0.33.</p>

<br>
<img width="715" height="118" alt="Screenshot 2026-04-22 at 7 30 28 PM" src="https://github.com/user-attachments/assets/5a8da3ee-6371-4256-ae78-1670146c5b7c" />
<p><i>Obr. 3 | Kód pre train-test split</i></p>

<h3>Škálovanie a PCA</h3>
<p>Po rozdelení dát som zistil, že dataset má príliš vysokú dimenzionalitu. Preto som použil PCA (Principal Component Analysis) a predtým dáta škáloval. Výsledkom bol dataset s približne 1000 stĺpcami pri zachovaní 97% informácie.</p>

<img width="1099" height="624" alt="Screenshot 2026-04-22 at 7 38 13 PM" src="https://github.com/user-attachments/assets/ef3e107f-52de-465f-821a-ca005eac0336" />
<p><i>Obr. 4 | Testovací dataset so 1134 stĺpcami</i></p>

<h2>2 | Základný model: tréning a vyhodnotenie</h2>

<p>Po preprocessingu a rozdelení dát som zvolil SVM model. Najprv som natrénoval základný model s odhadnutými parametrami.</p>

<p><i>Obr. 5 | Classification report #1 (základný model)</i></p>

<p>Výsledky ukázali potrebu optimalizácie hyperparametrov (C, gamma, class_weight). Model mal tendenciu častejšie klasifikovať obrázky ako psy. Preto som upravil váhy tried.</p>

<h2>3 | Využitie GridSearchCV na optimalizáciu</h2>

<p>Použil som GridSearchCV na nájdenie ideálnych hyperparametrov.</p>

<ul>
    <li><strong>Model:</strong> SVC (random_state=1)</li>
    <li><strong>Cross-Validation:</strong> 5-fold</li>
    <li><strong>Scoring:</strong> balanced_accuracy</li>
</ul>

<p><i>Viac o SVM parametroch <a href="https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html">tu</a>.</i></p>

<h3>Výsledok GridSearch</h3>
<p>Najlepšie parametre: <strong>C=1, class_weight={0:4,1:1}, gamma='scale', kernel='rbf'</strong></p>

<p><i>Obr. 6 | Classification report #2 (optimalizovaný model)</i></p>

<h3>Výsledky</h3>
<p>Model dosiahol približne 70% presnosť a znížil počet chybných klasifikácií.</p>

<h2>4 | Pipeline</h2>

<p>Projekt bol rozdelený do modulárnej štruktúry:</p>

<ul>
  <li><b>dataset</b> – surové obrázky</li>
  <li><b>models</b> – uložené modely</li>
  <li><b>pipeline</b> – tréning a inference pipeline + Flask app</li>
  <li><b>templates</b> – frontend</li>
  <li><b>research</b> – experimenty</li>
</ul>

<h3>Pipeline komponenty</h3>
<ul>
  <li><b>image_transformations.py</b> – preprocessing</li>
  <li><b>train_test_split.py</b> – rozdelenie dát</li>
  <li><b>model_creation.py</b> – tréning a uloženie modelu</li>
  <li><b>predict.py</b> – inference pipeline</li>
</ul>

<h3>Deployment</h3>
<p>Model bol nasadený ako webová aplikácia pomocou Flask na platforme Render. Používatelia môžu jednoducho nahrávať obrázky a získať predikciu.</p>

<h2>5 | Záver</h2>

<p>Pawcision je edukačný projekt zameraný na rozvoj praktických zručností. Projekt mi umožnil pracovať s komplexnými dátami, optimalizovať modely a prepojiť backend s frontendom.</p>

<p><i>Projekt <a href="https://pawcision.onrender.com">Pawcision</a></i></p>
