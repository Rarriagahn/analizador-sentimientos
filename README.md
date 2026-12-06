# Analizador de sentimientos

**Estudiante:** Ricardo Arriaga  
**Asignatura:** Computación en la Nube  
**Universidad:** Universidad Tecnológica de Honduras (UTH)

## Descripción

Aplicación web desarrollada con Streamlit que clasifica reseñas en inglés
como positivas, negativas o neutrales. La interfaz está en español y
muestra la categoría predicha junto con la confianza del modelo.

## Datos y entrenamiento

Se utilizó el conjunto [Amazon Fine Food Reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews).
Las reseñas de 1 o 2 estrellas se etiquetaron como negativas, las de 3
como neutrales y las de 4 o 5 como positivas.

En Google Colab se entrenó un modelo de regresión logística con TF-IDF.
Se utilizaron 12 000 reseñas para entrenamiento y 3 000 para prueba.
El modelo acertó 2 096 de las 3 000 reseñas de prueba, con una exactitud
del **69,87 %**.

## Enlaces

- Cuaderno de Google Colab con acceso de lectura: https://colab.research.google.com/drive/1RDf3EQdT4n7hNq9yeCAK6Qum-nchaU7i?usp=sharing
- Aplicación pública en Streamlit: https://ricardoarriaga-act3.streamlit.app/

## Evidencias

### Evaluación del modelo en Google Colab

El modelo clasificó correctamente 2 096 de las 3 000 reseñas de prueba,
con una exactitud del **69,87 %**.

![Reporte de evaluación y matriz de confusión](evaluacion-colab.png)

### Prueba de la aplicación publicada en Streamlit

La aplicación clasificó el texto `Love` como **Positivo** con un
**96,7 % de confianza**.

![Resultado del analizador en Streamlit](prueba-streamlit.png)

