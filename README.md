#  Classification des fleurs Iris avec Gradio

Ce projet propose une application interactive en **Python** qui :
- Utilise le dataset classique **Iris** de scikit-learn.
- Entraîne un modèle de **régression logistique** pour prédire l’espèce d’une fleur.
- Affiche une interface **Gradio** avec deux onglets :
  - **Prédiction** : saisie des mesures (sepal length, sepal width, petal length, petal width).
  - **Visualisation** : nuage de points coloré représentant les classes.

---

##  Visualisation du dataset

Voici un exemple de nuage de points (tu peux remplacer cette image par ton propre graphique) :

![Nuage de points Iris](https://upload.wikimedia.org/wikipedia/commons/5/56/Iris_dataset_scatterplot.svg)

-  **Setosa** : petites fleurs aux pétales courts.  
-  **Versicolor** : taille intermédiaire, pétales plus longs.  
-  **Virginica** : grandes fleurs aux pétales larges.

---

##  Exemples de fleurs

| **Espèce** | **Image** | **Caractéristiques** |
|-------------|------------|-----------------------|
| **Iris Setosa** | ![Iris Setosa](https://upload.wikimedia.org/wikipedia/commons/4/41/Iris_setosa_1.jpg) | Petits pétales violets, sépales arrondis, fleur compacte. |
| **Iris Versicolor** | ![Iris Versicolor](https://upload.wikimedia.org/wikipedia/commons/9/9f/Iris_versicolor_3.jpg) | Pétales bleus à violets, taille moyenne, forme élégante. |
| **Iris Virginica** | ![Iris Virginica](https://upload.wikimedia.org/wikipedia/commons/3/38/Iris_virginica.jpg) | Grandes fleurs violettes, pétales larges et ouverts. |

---

## Installation

1. Cloner le projet ou copier le script `app.py`.
2. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
