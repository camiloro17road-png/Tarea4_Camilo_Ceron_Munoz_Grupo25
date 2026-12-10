# IA T4-A — Comparación de prompts para generación del
dashboard
## Comparación de los outputs: ¿cuál fue más útil? ¿Cuánto código funcional generó cada uno?
El prompt específico fue más útil porque permitió obtener un dashboard mejor organizado y enfocado en los objetivos del análisis exploratorio de datos.
Aspecto	Prompt vago	Prompt específico
Estructura	Básica	Organizada en cuatro secciones
Variables	No definidas	Tres variables identificadas
Filtros	No especificados	Selectbox y sliders
Gráficos	Generales	Específicos para el análisis
Prueba estadística	No definida	Correlación de Pearson
Hallazgos	Limitados	Orientados a resultados y recomendaciones

En cuanto al código funcional, el prompt vago generó aproximadamente entre 15 y 25 líneas de código básico, mientras que el específico permitió generar una estructura más completa, de aproximadamente 50 a 80 líneas, con filtros, gráficos y análisis estadístico. Estas cantidades son estimaciones comparativas, no un conteo exacto de los archivos generados.
4. ¿Usaste alguno de los dos como base para tu dashboard real? ¿Qué modificaste y por qué?
Sí. Utilicé el prompt específico como base para desarrollar mi dashboard real en Streamlit, porque proporcionó una estructura más clara y permitió organizar mejor los resultados del análisis exploratorio de datos.

Realicé modificaciones para adaptar el código a las características reales del conjunto de datos del IDEAM. También ajusté los nombres de las columnas, los filtros y las visualizaciones para que correspondieran con la información disponible.

Además, incorporé los principales hallazgos del análisis, como la presencia frecuente de registros de PM10 y las correlaciones entre promedio y mediana (0,99), y entre el percentil 98 y el valor máximo (0,96).

Estos cambios permitieron que el dashboard presentara información más comprensible para personas sin conocimientos técnicos y facilitara la interpretación de los resultados.
 
 # IA T4-B — IA como revisora del código del dashboard
 Sugerencias completas de la IA
## Después de revisar el código de mi dashboard de calidad del aire en Colombia, la IA propuso realizar algunos ajustes para mejorar su funcionamiento, presentación e interpretación de los resultados.

Las sugerencias fueron las siguientes:

1. Agregar filtros numéricos: incorporar controles deslizantes (slider) para seleccionar los rangos de concentración de las variables promedio y mediana.

2. Verificar las columnas del dataset: comprobar que los nombres de las columnas utilizadas en el código coincidan con los datos reales del IDEAM.

3. Convertir las variables numéricas: transformar las columnas promedio, mediana, latitud y longitud a formatos numéricos para evitar errores en los cálculos y gráficos.

4. Mejorar el manejo de datos faltantes: evitar errores cuando existan registros vacíos o valores que no puedan convertirse a números.

5. Incorporar una prueba estadística: calcular la correlación de Pearson entre promedio y mediana para identificar el grado de relación entre ambas variables.

6. Mejorar las visualizaciones: presentar gráficos con títulos, etiquetas y explicaciones que faciliten la interpretación de los resultados.

7. Optimizar el mapa geográfico: mostrar únicamente las estaciones que tengan coordenadas válidas y evitar errores cuando no existan ubicaciones disponibles.

8. Mejorar la presentación de los resultados: organizar el dashboard mediante indicadores, filtros, gráficos, tabla de datos y narrativa analítica para facilitar su comprensión por parte de usuarios no técnicos.
2. Decisión frente a cada sugerencia y justificación
Sugerencia de la IA	Decisión	Justificación
Agregar filtros numéricos con slider.	Acepto	Permiten seleccionar rangos de concentración y analizar los datos con mayor precisión.
Verificar los nombres de las columnas.	Acepto	Es necesario utilizar los nombres reales del archivo del IDEAM para evitar errores.
Convertir las variables a formato numérico.	Acepto	Facilita los cálculos estadísticos y evita problemas al construir los gráficos.
Mejorar el manejo de datos faltantes.	Acepto	Permite que el dashboard funcione aunque existan registros incompletos.
Incorporar correlación de Pearson.	Acepto	Ayuda a identificar la relación entre las mediciones de promedio y mediana.
Mejorar las visualizaciones.	Acepto	Los títulos, etiquetas y explicaciones hacen que los resultados sean más fáciles de comprender.
Optimizar el mapa geográfico.	Acepto	Permite visualizar correctamente las estaciones que tienen coordenadas válidas.
Mejorar la presentación de los resultados.	Adapto	Mantengo la estructura original, pero organizo mejor los indicadores, filtros, gráficos y narrativa analítica para conservar la identidad del dashboard.

3. Código final de app.py
Se aplicaron las sugerencias aceptadas y la adaptación propuesta. Se conserva la fuente de datos del IDEAM, los filtros por departamento y contaminante, los indicadores, el mapa, las visualizaciones y la narrativa analítica.

También se agregaron los sliders para promedio y mediana y el cálculo de correlación de Pearson.
import streamlit as stimport pandas as pdimport plotly.express as px# =====================================# CONFIGURACIÓN GENERAL# =====================================st.set_page_config(    page_title="Dashboard Calidad del Aire - Colombia",    layout="wide")st.title("Análisis de la calidad del aire en Colombia")st.markdown(    "Análisis interactivo de contaminantes atmosféricos "    "por departamento, municipio y año.")# =====================================# CARGA Y PREPARACIÓN DE DATOS# =====================================@st.cache_datadef cargar_datos():    url = "https://www.datos.gov.co/resource/kekd-7v7h.csv?$limit=50000"    df = pd.read_csv(url)    columnas_numericas = [        "latitud", "longitud", "promedio", "mediana"    ]    for columna in columnas_numericas:        if columna in df.columns:            df[columna] = pd.to_numeric(



4. Explicación de los cambios realizados
Elemento	Mejora implementada
Filtros	Departamento, contaminante, promedio y mediana.
Indicadores	Registros, promedio, máximo y estaciones.
Estadística	Correlación de Pearson.
Gráficos	Barras, líneas y dispersión.
Mapa	Ubicación de estaciones con coordenadas válidas.
Narrativa	Explicación de resultados y recomendaciones.
Validaciones	Control de columnas y valores faltantes.

 # IA T4-C — Error en comunicación de resultados
estadísticos

## Texto generado por la IA
Se identificó una relación muy alta entre los valores promedio y la mediana de las mediciones de calidad del aire, con una correlación de 0,99. Esto significa que ambas mediciones presentan un comportamiento muy similar dentro de los datos analizados. Para la empresa, este resultado facilita la interpretación y el seguimiento de la información, ya que los dos indicadores muestran tendencias semejantes. Se recomienda continuar monitoreando los contaminantes atmosféricos para identificar posibles cambios y apoyar la toma de decisiones ambientales.
2. Evaluación crítica
¿La IA comunicó la correlación sin afirmar causalidad? ¿O comete ese error?

La IA comunicó correctamente la relación entre las variables sin afirmar que una sea la causa de la otra. Explicó que el promedio y la mediana presentan un comportamiento similar, lo cual corresponde a una correlación alta de 0,99.

¿El lenguaje es realmente accesible para un no técnico o usa jerga disfrazada?

El lenguaje es relativamente sencillo, pero utiliza términos como correlación, mediana e indicadores, que pueden resultar difíciles para una persona sin conocimientos estadísticos. Por eso, es conveniente utilizar expresiones más cotidianas y explicar el resultado de manera directa.

¿Es el texto conciso y accionable o es vago y académico?

El texto es conciso y presenta una recomendación de seguimiento ambiental. Sin embargo, la recomendación puede ser más concreta, indicando la importancia de revisar periódicamente las mediciones de los contaminantes y prestar atención a los cambios que se presenten.
3. Reescritura del texto corregido
Versión final para el dashboard
Hallazgo: Comportamiento similar entre las mediciones

Se encontró que los valores promedio y mediana de las mediciones de calidad del aire presentan resultados muy similares, con una relación de 0,99. Esto indica que cuando una de estas mediciones aumenta o disminuye, la otra generalmente presenta un comportamiento parecido. Este resultado facilita la revisión de la información y permite comprender mejor los registros de calidad del aire. Se recomienda continuar revisando periódicamente las mediciones de los contaminantes para identificar cambios y tomar decisiones oportunas que contribuyan al cuidado del medio ambiente.




Este es el texto que se debe utilizar en la sección de hallazgos del dashboard, reemplazando la explicación anterior.
4. Reflexión
Considero que pedirle a la inteligencia artificial que comunique resultados estadísticos para personas sin conocimientos técnicos representa un reto, porque no basta con solicitar que utilice palabras sencillas. También es necesario darle instrucciones claras para que explique los resultados sin confundir una relación entre variables con una relación de causa y efecto.

# Referencias bibliográficas

GitHub. (s. f.). GitHub documentation. https://docs.github.com

McKinney, W. (2022). Python for data analysis (3rd ed., pp. 281–317). O'Reilly Media. https://wesmckinney.com/book/

Streamlit. (s. f.). Streamlit documentation. https://docs.streamlit.io
