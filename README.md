# Análisis exploratorio de la difusión de una publicación en LinkedIn

Estudio de caso de una publicación sobre el inicio de la docencia universitaria. El objetivo es caracterizar la evolución temporal de su difusión, la intensidad de interacción y la concentración de la participación, y examinar qué inferencias pueden hacerse a partir de datos agregados.

**Periodo observado:** 24/09/2026–22/12/2026 (90 días, UTC).  
**Unidad temporal:** día.  
**Fuente:** LinkedIn Analytics, transcripción manual de los paneles de publicación y de cuenta. [Publicación original](https://www.linkedin.com/feed/update/urn:li:activity:7529862129957388288/).

## Resultados principales

| Indicador | Resultado |
| --- | ---: |
| Impresiones de la publicación | 195.557 |
| Miembros alcanzados | 118.104 |
| Impresiones por miembro alcanzado | 1,66 |
| Cuota de impresiones del post sobre las de la cuenta | 99,26 % |
| Interacciones del panel de detalle | 629 |
| Impresiones / interacciones, 21–24 nov. | 89.156 / 250 |
| Impresiones / interacciones, 30 nov.–4 dic. | 79.291 / 281 |
| Tasa por impresión, primera / segunda ventana | 0,280 % / 0,354 % |
| Variación relativa de la tasa entre ventanas | +26,4 % |
| Pearson, incrementos diarios (n = 18) | 0,967 |
| Pearson excluyendo el máximo de impresiones (n = 17) | 0,977 |
| Autores / aportaciones | 45 / 67 |
| Cuota de los seis autores más activos | 41,8 % |

![Evolución diaria](graficas/01_dos_oleadas.png)

La covariación temporal es consistente con una relación entre exposición y actividad, pero no identifica una dirección causal. El resultado debe leerse como evidencia descriptiva del caso, no como una estimación del efecto del sistema de recomendación.

## Reproducción

Requisitos: Python 3.11 o superior compatible con las dependencias de `requirements.txt`. Desde la raíz del repositorio:

```bash
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
python validar_datos.py
jupyter lab
```

Abrir [Anatomia_de_una_publicacion_viral.ipynb](Anatomia_de_una_publicacion_viral.ipynb) y ejecutar las celdas en orden. También es posible ejecutar un notebook nuevo sin interfaz gráfica:

```bash
jupyter nbconvert --to notebook --execute Anatomia_de_una_publicacion_viral.ipynb --output ejecutado.ipynb
```

El notebook incluye las salidas y las tablas de respaldo; usa los CSV de `datos/` si están presentes. Las figuras se exportan a `graficas/` al ejecutar el notebook desde la raíz.

## Estructura

```text
.
├── Anatomia_de_una_publicacion_viral.ipynb
├── README.md
├── requirements.txt
├── validar_datos.py
├── datos/
│   ├── README.md
│   ├── serie_diaria_cuenta.csv
│   ├── metricas_post.csv
│   ├── distribucion_aportaciones.csv
│   └── distribucion_hilos.csv
└── graficas/
    └── 01_...png a 07_...png
```

## Metodología

1. **Transformación temporal.** Para cada día t, los incrementos de impresiones e interacciones se obtienen mediante diferencias de primer orden entre acumulados consecutivos. Se comprueba que las series son monótonas, sin fechas duplicadas y consistentes con los totales.
2. **Comparación entre ventanas.** Se seleccionan dos intervalos de actividad elevada mediante inspección visual. La tasa de interacción es 100 × (suma de interacciones / suma de impresiones) de cada ventana. Es una razón de totales ponderada implícitamente por impresiones, no la media de tasas diarias.
3. **Asociación lineal.** Se estima el coeficiente de Pearson sobre incrementos diarios del 21/11 al 08/12. Se repite el cálculo excluyendo el día de máximo alcance. La ventana y el análisis de sensibilidad son descriptivos; no se usa un contraste de significación ni se asume independencia temporal.
4. **Concentración.** Se expande internamente la distribución de frecuencias de aportaciones y se calcula la cuota acumulada de los autores ordenados en sentido descendente, además de HHI = Σ pᵢ² y su inverso. Se excluyen identificadores, textos y datos individuales.
5. **Circulación.** Se comparan envíos privados y compartidos públicos como tipos de acciones observadas. No se asignan impresiones ni efectos a cada vía de difusión.

## Datos y limitaciones

- La serie diaria es **de cuenta**, no del post individual. Aunque la publicación representa el 99,26 % del total de impresiones de la cuenta, no puede asumirse que ese porcentaje sea constante cada día.
- El panel de detalle registra 629 interacciones y el ranking 628. La diferencia se conserva y no se reconcilia sin información adicional.
- Las tasas no representan probabilidades individuales: impresiones y acciones pueden repetirse dentro de un mismo miembro.
- Los datos son una transcripción de una captura de analíticas; no una exportación oficial ni un registro de eventos.
- No hay asignación experimental, marcas temporales individuales ni variables sobre las recomendaciones. La correlación, el desfase temporal y la concentración no identifican mecanismos causales.
- No se incluyen nombres, textos ni identificadores de comentaristas. La distribución de hilos recoge los cuatro tamaños registrados; no permite reconstruir la conversación.

Consulta [el diccionario de datos](datos/README.md) antes de utilizar las tablas.

## Análisis adicionales

Algunas cuestiones que se pueden estudiar con los CSV:

- Sensibilidad de la tasa a cambios en la delimitación de las dos ventanas.
- Correlaciones cruzadas para desfases de −3 a +3 días, informando el tamaño muestral válido para cada desfase y la autocorrelación de las series.
- Comparación de la concentración mediante HHI, coeficiente de Gini o curva acumulada; contrastar contra distribuciones de referencia.
- Comparación del ritmo de crecimiento absoluto y relativo entre fases, evitando confundir acumulados con incrementos.

Se agradecen propuestas de métricas alternativas, correcciones metodológicas y resultados reproducibles mediante issues o pull requests. Si utilizas los datos, cita el repositorio y conserva las limitaciones de las fuentes.
