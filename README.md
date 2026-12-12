# Railway Performance Monitor – Análisis de eficiencia del transporte ferroviario

El proyecto **Railway Performance Monitor** consiste en desarrollar una plataforma de análisis de datos centrada en evaluar la eficiencia del transporte ferroviario en España, especialmente en los servicios de Cercanías y trenes regionales.

El objetivo principal es identificar posibles ineficiencias operativas mediante el análisis de retrasos, incidencias, puntualidad y rendimiento de los servicios ferroviarios, detectando patrones relacionados con determinadas estaciones, líneas y franjas horarias.

Para ello, se utilizarán **APIs públicas y fuentes de datos abiertos**, principalmente Trenalia API y Renfe Open Data, que permitirán recopilar información real sobre trenes, estaciones, horarios e incidencias. Se desarrollará un proceso automatizado de extracción de datos para almacenar observaciones periódicas y construir un histórico propio que permita analizar la evolución del servicio.

El proyecto seguirá una arquitectura **Medallion (Bronze, Silver y Gold)**:

- **Bronze:** almacenamiento de las respuestas originales de las APIs en formato JSON, conservando los datos sin modificar.
- **Silver:** limpieza, normalización, validación y transformación de los datos para garantizar su calidad y consistencia.
- **Gold:** creación de modelos analíticos y KPIs orientados al negocio, como retraso medio, porcentaje de puntualidad, frecuencia de incidencias y rendimiento por estación.

La solución utilizará Python para la ingesta y transformación de datos, Parquet y DuckDB para el almacenamiento y procesamiento analítico, y Streamlit junto con Plotly para desarrollar una interfaz interactiva.

Finalmente, se construirá un dashboard que permita visualizar la evolución de la puntualidad, identificar las estaciones y franjas horarias más problemáticas y comparar el rendimiento de los distintos servicios.

**El resultado esperado** es un pequeño producto de datos capaz de transformar información ferroviaria pública en conocimiento útil para la toma de decisiones, identificando patrones de ineficiencia y proponiendo posibles mejoras en la planificación y gestión del transporte ferroviario.