# Reporte de análisis de imágenes

## 5.5 Morfología Matemática

Este reporte resume el análisis morfológico aplicado a las imágenes de `data` usando Top-Hat blanco, Top-Hat negro, gradiente morfológico y umbralización de Otsu.

- Carpeta de entrada: `preprocessed`
- Radio del elemento estructurante: `6px`
- Salida de imágenes: `morphology\images`

### Resumen
- Imágenes analizadas: **22**
- posibles microaneurismas o hemorragias: **16**
- hallazgos mixtos: **3**
- posibles exudados: **3**

### Resultados por imagen
| Imagen | Candidatos claros | Candidatos oscuros | Umbral claro | Umbral oscuro | Clasificación |
|---|---:|---:|---:|---:|---|
| 00a8624548a9.png | 2 | 36 | 46.00 | 41.00 | posibles microaneurismas o hemorragias |
| 0a09aa7356c0.png | 15 | 14 | 26.00 | 41.00 | hallazgos mixtos |
| 0a1076183736.png | 5 | 25 | 28.00 | 27.00 | posibles microaneurismas o hemorragias |
| 0a3202889f4d.png | 7 | 19 | 33.00 | 19.00 | posibles microaneurismas o hemorragias |
| 0a38b552372d.png | 1 | 23 | 39.00 | 60.00 | posibles microaneurismas o hemorragias |
| 0a4e1a29ffff.png | 3 | 18 | 32.00 | 51.00 | posibles microaneurismas o hemorragias |
| 0a61bddab956.png | 6 | 21 | 39.00 | 44.00 | posibles microaneurismas o hemorragias |
| 0a74c92e287c.png | 5 | 24 | 31.00 | 41.00 | posibles microaneurismas o hemorragias |
| 0a85a1e8f9e9.png | 7 | 21 | 64.00 | 76.00 | hallazgos mixtos |
| 0a902c80d5da.png | 4 | 23 | 31.00 | 49.00 | posibles microaneurismas o hemorragias |
| 0a9ec1e99ce4.png | 12 | 6 | 33.00 | 45.00 | posibles exudados |
| 0abf0c485f66.png | 2 | 21 | 27.00 | 35.00 | posibles microaneurismas o hemorragias |
| 0ac436400db4.png | 3 | 7 | 34.00 | 48.00 | posibles exudados |
| 0ad7f631dedb.png | 4 | 17 | 40.00 | 42.00 | posibles microaneurismas o hemorragias |
| 0ada12c0e78f.png | 6 | 25 | 32.00 | 33.00 | posibles microaneurismas o hemorragias |
| 0ae2dd2e09ea.png | 6 | 12 | 30.00 | 36.00 | hallazgos mixtos |
| 0af296d2f04a.png | 9 | 15 | 51.00 | 59.00 | posibles exudados |
| 0afbeeef0ff7.png | 4 | 18 | 40.00 | 60.00 | posibles microaneurismas o hemorragias |
| 0afdfe5f422c.png | 5 | 15 | 48.00 | 54.00 | posibles microaneurismas o hemorragias |
| 0b00f8a77510.png | 4 | 23 | 43.00 | 47.00 | posibles microaneurismas o hemorragias |
| 0b2ea8f268cf.png | 2 | 13 | 72.00 | 66.00 | posibles microaneurismas o hemorragias |
| 0b3efe669365.png | 2 | 30 | 27.00 | 38.00 | posibles microaneurismas o hemorragias |

### Interpretación
Las regiones brillantes pequeñas se asocian a posibles exudados; las regiones oscuras pequeñas se asocian a posibles microaneurismas o hemorragias. La clasificación es heurística y sirve como apoyo exploratorio, no como diagnóstico clínico.
