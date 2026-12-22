# Diccionario de datos

Tablas UTF-8, separador coma, sin índices. Corte consultado el 22/12/2026. Las cifras se transcribieron de LinkedIn Analytics; no son una exportación oficial.

## serie_diaria_cuenta.csv

90 filas; clave única: fecha_utc.

| Campo | Tipo | Descripción |
| --- | --- | --- |
| fecha_utc | date | Día de observación (ISO 8601, UTC). |
| impresiones_acumuladas_cuenta | integer | Conteo acumulado de impresiones en el periodo de la cuenta. |
| interacciones_acumuladas_cuenta | integer | Conteo acumulado de interacciones de la cuenta. |

Los incrementos diarios se calculan por diferencia respecto al día anterior. Ambos acumulados comienzan en cero. No son estadísticas diarias exclusivas de una publicación.

## metricas_post.csv

Una fila por indicador y una columna de valor numérico entero. Las filas con sufijo cuenta_90_dias son métricas de la cuenta; las demás corresponden al post.

| Métrica | Unidad / definición |
| --- | --- |
| impresiones_post | Número de impresiones (puede repetir miembros). |
| miembros_alcanzados_post | Miembros únicos alcanzados. |
| porcentaje_impresiones_fuera_red | Porcentaje mostrado fuera de la red. |
| porcentaje_impresiones_dentro_red | Porcentaje mostrado dentro de la red. |
| reacciones | Reacciones registradas. |
| comentarios_y_respuestas | Aportaciones registradas en comentarios y respuestas. |
| compartidos_publicos | Compartidos públicos registrados. |
| guardados | Acciones de guardado. |
| envios_privados | Envíos registrados por mensaje privado. |
| visitas_perfil | Visitas de perfil atribuidas al post. |
| seguidores_atribuidos | Nuevos seguidores atribuidos al post. |
| interacciones_detalle_post | Total de interacciones de la vista de detalle. |
| interacciones_ranking_post_90_dias | Total del post en la vista histórica de ranking. |
| impresiones_cuenta_90_dias | Total de impresiones de la cuenta en el periodo. |
| interacciones_cuenta_90_dias | Total de interacciones de la cuenta en el periodo. |

## distribucion_aportaciones.csv

| Campo | Tipo | Descripción |
| --- | --- | --- |
| aportaciones_por_autor | integer | Número de comentarios o respuestas por autor. |
| numero_de_autores | integer | Frecuencia absoluta de autores con ese número de aportaciones. |

Las frecuencias suman 45 autores; el producto ponderado suma 67 aportaciones.

## distribucion_hilos.csv

| Campo | Tipo | Descripción |
| --- | --- | --- |
| respuestas_por_hilo | integer | Número de respuestas en un hilo recogido. |
| numero_de_hilos | integer | Frecuencia absoluta de hilos con ese tamaño. |

Cuatro hilos recogidos y 30 respuestas sumadas entre ellos. No equivale necesariamente al conjunto completo de hilos ni permite reconstruir la red de interacción. No hay identificadores de personas o de comentarios.
