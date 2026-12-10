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
 
