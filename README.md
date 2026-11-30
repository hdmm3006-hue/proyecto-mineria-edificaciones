# Proyecto integrador — Minería de Datos
**Henry David Muñoz Molina**  
Universidad Santo Tomás, Tunja · Ingeniería de Datos e Inteligencia Artificial · IDT5A

## Descripción
El proyecto analiza una base de elaboración propia de 15.010 registros de edificaciones en seis ciudades colombianas. El análisis comprende validación y limpieza, exploración estadística, segmentación mediante K-Means, visualización con PCA y un experimento de regresión mediante Random Forest. Su relación con el ODS 11 se centra en la organización y el análisis de información sobre edificaciones.

## Resultados
K-Means identifica dos perfiles de 9.893 y 5.117 registros, con medias de 13,00 y 32,25 pisos y un coeficiente de silueta de 0,2499. Los dos primeros componentes principales explican el 50,09 % de la varianza. Random Forest obtiene un MAE de 8,617 pisos y un R² de 0,0484 en el conjunto de prueba. La comparación con la capa de construcciones de Catastro Bogotá es descriptiva e independiente. Los resultados no constituyen una certificación de seguridad sísmica ni una estimación representativa del parque edificador colombiano.

## Estructura
- `data/`: datos originales, procesados y respuesta externa archivada.
- `analysis.py`: limpieza, análisis exploratorio, K-Means, PCA y estabilidad.
- `external_data.py`: consulta y procesamiento de información catastral.
- `predictive.py`: regresión y evaluación frente al modelo de referencia.
- `run_all.py`: ejecución integral.
- `Proyecto_Mineria_Completo.ipynb`: metodología y resultados.
- `results/` y `figures/`: resultados numéricos y gráficos.
- `report/`: artículo IEEE en inglés y código LaTeX.
- `FUENTES_Y_TRAZABILIDAD.md`: procedencia y alcance de los datos.

## Reproducibilidad
Entorno evaluado: Python 3.13.5. Las versiones de las dependencias figuran en `requirements.txt` y `results/environment.json`.

```bash
python -m pip install -r requirements.txt
python run_all.py
```

La ejecución reproduce el análisis y la respuesta oficial archivada sin conexión adicional después de instalar las dependencias. El argumento `--refresh` de `external_data.py` permite obtener una nueva respuesta del servicio externo, independiente del corte de datos del informe.

Repositorio: https://github.com/hdmm3006-hue/proyecto-mineria-edificaciones
