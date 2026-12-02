# Analizador de Sentimientos NLP

## Información del proyecto

- **Estudiante:** Romel Donaldo Barahona Márquez
- **Asignatura:** Computación en la Nube
- **Docente:** Ing. Asalia Zavala
- **Proyecto:** Servicio Web de Análisis de Sentimientos (NLP)

## Descripción

Este proyecto consiste en desarrollar un servicio web de Procesamiento de Lenguaje Natural (NLP) capaz de analizar comentarios y reseñas de usuarios para clasificarlos automáticamente en tres categorías:

- **Positivo:** comentarios que expresan satisfacción.
- **Negativo:** comentarios que expresan insatisfacción.
- **Neutral:** comentarios que no expresan una opinión claramente positiva o negativa.

El modelo fue entrenado utilizando Python y Scikit-Learn en Google Colab, mediante las técnicas TF-IDF y Regresión Logística.

## Tecnologías utilizadas

- Python
- Google Colab
- Kaggle
- Pandas
- Scikit-Learn
- Joblib
- Streamlit
- GitHub

## Base de datos

Se utilizó el conjunto de datos Amazon Fine Food Reviews, disponible en Kaggle.

[Descargar dataset de Amazon Fine Food Reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)

Las calificaciones fueron convertidas en tres categorías:

| Calificación | Sentimiento |
|---|---|
| 1 y 2 estrellas | Negativo |
| 3 estrellas | Neutral |
| 4 y 5 estrellas | Positivo |

Se trabajó con una muestra balanceada de 15,000 comentarios.

## Entrenamiento del modelo

El conjunto de datos se dividió de la siguiente manera:

- 80 % para entrenamiento (12,000 registros).
- 20 % para pruebas (3,000 registros).

Se utilizó un Pipeline de Scikit-Learn compuesto por TfidfVectorizer y LogisticRegression.

## Estructura del proyecto

```text
analizador-sentimientos/
│
├── app.py
├── requirements.txt
├── modelo_sentimientos.joblib
├── entrenamiento.ipynb
└── README.md
```

## Instalación y ejecución local

1. Clonar el repositorio:
git clone https://github.com/rommelmarquez76-creator/analizador-sentimientos.git

2. Entrar a la carpeta:
cd analizador-sentimientos

3. Instalar las dependencias:
pip install -r requirements.txt

4. Ejecutar la aplicación:
streamlit run app.py

## Enlaces del proyecto

- **Repositorio GitHub:** https://github.com/rommelmarquez76-creator/analizador-sentimientos
- **Dataset Kaggle:** https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews
- **Notebook Google Colab:** https://colab.research.google.com/drive/1xGSDjbnAKtpmpFKCellAwC3xls3tvZZl?usp=sharing
- **Aplicación Streamlit:** https://rommelmarquez76-creator-analizador-sentimientos-app-qhmoiy.streamlit.app/

## Evidencias
### La evaluación del modelo en Google Colab
### Aplicación funcionando en Streamlit
<img width="766" height="862" alt="image" src="https://github.com/user-attachments/assets/6d39182c-7575-4658-a496-cfc59026e5ed" />
<img width="767" height="862" alt="image" src="https://github.com/user-attachments/assets/ef788c29-419e-49d0-96cd-fc00cb5d512d" />
<img width="756" height="862" alt="image" src="https://github.com/user-attachments/assets/d99d2377-0d49-4867-877c-a62e5a98da39" />

## Resultados de la evaluación del modelo

El modelo fue evaluado utilizando 3,000 comentarios de prueba.

### Métricas obtenidas

- Accuracy: 71.47 %.

| Sentimiento | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Negativo | 0.72 | 0.69 | 0.71 |
| Neutral | 0.63 | 0.65 | 0.64 |
| Positivo | 0.79 | 0.81 | 0.80 |

### Análisis de resultados

El modelo obtuvo una exactitud general del 71.47 %. La categoría positiva presentó el mejor desempeño, con un F1-score de 0.80, mientras que la categoría neutral obtuvo el menor desempeño, con un F1-score de 0.64.

La matriz de confusión permitió identificar dificultades para distinguir algunos comentarios negativos y neutrales.

### Conclusión de la evaluación

El modelo logró clasificar correctamente una parte importante de los comentarios de prueba. Sin embargo, se identificaron oportunidades de mejora, especialmente en la clasificación de sentimientos neutrales. Se recomienda mejorar los datos de entrenamiento y experimentar con otros parámetros para aumentar su rendimiento.
## Conclusión
### Análisis de las pruebas de funcionamiento

Se realizaron tres pruebas utilizando comentarios en inglés para comprobar el funcionamiento del analizador de sentimientos.

- **Prueba positiva:** el comentario obtuvo una clasificación positiva con una confianza del 95.95%.
- **Prueba negativa:** el comentario obtuvo una clasificación negativa con una confianza del 91.28%.
- **Prueba neutral:** el comentario fue clasificado incorrectamente como negativo, con una confianza del 60.06%.

Los resultados demuestran que el modelo reconoce correctamente los comentarios positivos y negativos de las pruebas realizadas. Sin embargo, presenta dificultades para identificar algunos comentarios neutrales.

Como mejora futura, se recomienda ampliar y mejorar los datos de entrenamiento de la categoría neutral para aumentar la capacidad de clasificación del modelo.
