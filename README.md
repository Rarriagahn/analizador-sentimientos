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

- Cuaderno de Google Colab con acceso de lectura: pendiente de agregar.
- Aplicación pública en Streamlit: pendiente de publicar.

## Evidencias

- Evaluación del modelo en Colab: pendiente de agregar la captura.
- Aplicación publicada en Streamlit: pendiente de agregar la captura.