<a href="https://pawcision.onrender.com"><img src="pipeline/static/brand/logo-full.png"></a>
<hr>
<h1>PAWCISION | Precise Recognition</h1>

<h2>Abstrakt</h2>
<p>
Pawcision je vzdelávací projekt pozostávajúci z Support Vector Classifier (SVC) ML modelu, trénovaného na 2000 obrázkoch psov a mačiek, spolu s jeho nasadením <a href="https://pawcision.onrender.com">tu</a>. Cieľom projektu je vytvoriť používateľsky jednoduchú platformu, kde môžu používatelia interagovať s modelom rozpoznávania obrázkov, ktorý určuje, či obrázok obsahuje psa alebo mačku. Model je nasadený pomocou Flask na Render.
</p>

<p>Pre kompletný research kód pozri main-2.ipynb.</p>

<h2>Hlavné body projektu</h2>
<ul>
  <li>Dataset, čistenie dát a preprocessing</li>
  <li>Základný model: tréning a evaluation</li>
  <li>Použitie GridSearchCV na nájdenie ideálnych hyperparametrov</li>
  <li>Model pipelines</li>
  <li>Deployment</li>
  <li>Záver</li>
</ul>

<h2>1 | Dataset, čistenie dát a preprocessing</h2>

<h3>Špecifiká datasetu</h3>
<p>
Jednou z najdôležitejších častí každého ML projektu je výber správnych dát. Použil som dataset 
<a href="https://huggingface.co/datasets/AlvaroVasquezAI/Animal_Image_Classification_Dataset">AlvaroVasquezAI/Animal_Image_Classification_Dataset</a>, ktorý obsahuje 3000 obrázkov:
</p>
<ul>
  <li>1000 obrázkov psov</li>
  <li>1000 obrázkov mačiek</li>
  <li>1000 obrázkov hadov</li>
</ul>

<h3>Načítanie dát a preprocessing</h3>
<p>
Po načítaní datasetu som odstránil všetky obrázky hadov, keďže neboli relevantné pre rozsah projektu. Následne som vizualizoval niektoré obrázky a zistil som, že majú rozlíšenie 256x256 pixelov. Pre každý obrázok som aplikoval tieto kroky:
</p>
<ul>
  <li>Zmena veľkosti na 128x128 pixelov (redukcia zložitosti - dimenzionality)</li>
  <li>Normalizácia (Min-Max)</li>
  <li>Zvýšenie kontrastu pomocou histogram equalization</li>
  <li>Extrakcia vlastností pomocou HOG</li>
</ul>

<p>
HOG som zvolil, pretože v predchádzajúcich experimentoch neupravené pixelové dáta neboli dostatočné na dosiahnutie presnosti aspoň ~70%.
</p>

<br>
<img width="638" height="421" alt="image" src="https://github.com/user-attachments/assets/0ba87a1d-6710-493b-8a02-bce8a80b23b3" />
<p><i>Obr. 1 | Ukážka preprocesovaného obrázka s HOG reprezentáciou (len na vizualizáciu pre človeka).</i></p>

<p>
Všetky obrázky boli prevedené na listy a spojené do jednej matice. Výsledný dataset obsahoval 2000 riadkov (každý obrázok) a 14400 stĺpcov (HOG features).
</p>

<br>
<img width="1105" height="622" alt="Screenshot" src="https://github.com/user-attachments/assets/5880c49f-08ea-47fc-abb9-7e8f438d728d" />
<p><i>Obr. 2 | Matica vlastností (1000 obrázkov psov × 14400 vlastností)</i></p>

<h3>Train-Test Split</h3>
<p>
Pred ďalším spracovaním som dataset rozdelil na tréningové a testovacie dáta v pomere 0.66:0.33 (%).
</p>

<br>
<img width="715" height="118" alt="Screenshot" src="https://github.com/user-attachments/assets/5a8da3ee-6371-4256-ae78-1670146c5b7c" />
<p><i>Obr. 3 | Implementácia train-test split</i></p>

<h3>Škálovanie & PCA</h3>
<p>
Kvôli vysokej dimenzionalite dát som použil škálovanie a následne PCA. PCA zredukovalo dataset na približne 1000 vlastností pri zachovaní 97% informácií.
</p>

<img width="1099" height="624" alt="Screenshot" src="https://github.com/user-attachments/assets/ef3e107f-52de-465f-821a-ca005eac0336" />
<p><i>Obr. 4 | Redukovaný dataset s 1134 features</i></p>

<h2>2 | Základný model: tréning a evaluácia</h2>
<p>
Po preprocessingu a rozdelení dát som použil SVM model. Najprv som trénoval základný model s parametrami, ktoré som považoval za vhodné.
</p>

<p>
Výsledky ukázali bias smerom k predikcii psov. Preto som upravil class_weight, aby bol model viac penalizovaný za nesprávnu klasifikáciu mačiek.
</p>

<h2>3 | GridSearchCV a optimalizácia</h2>
<p>
Použil som GridSearchCV na nájdenie ideálnych hyperparametrov.
</p>

<p><b>C=1, class_weight={0:4, 1:1}, gamma='scale', kernel='rbf'</b></p>

<p>
Tento model dosiahol približne 74% accuracy a lepšie vyváženie medzi triedami.
</p>

<h2>Pipeline</h2>
<p>
Projekt som rozdelil do viacerých častí pre lepšiu organizáciu:
</p>

<ul>
  <li><b>image_transformations.py</b> – preprocessing a feature extraction</li>
  <li><b>train_test_split.py</b> – rozdelenie dát</li>
  <li><b>model_creation.py</b> – tréning a uloženie modelu</li>
  <li><b>predict.py</b> – inference pipeline</li>
</ul>

<h3>Deployment</h3>
<p>
Model som nasadil ako webovú aplikáciu pomocou Flask na platforme Render. Používateľ môže nahrať obrázok a okamžite získať predikciu.
</p>

<h2>Záver</h2>
<p>
Projekt Pawcision mi umožnil získať praktické skúsenosti s ML pipeline, spracovaním dát, optimalizáciou modelov a deploymentom.
</p>

<p><i>Projekt <a href="https://pawcision.onrender.com">Pawcision</a></i></p>
