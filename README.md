# Procesamiento de imágenes retinianas (sin ML)

Pipeline académico de procesamiento de imágenes para resaltar estructuras retinianas usando
preprocesamiento, análisis en frecuencia (FFT), morfología matemática y detección de bordes.
Genera reportes y visualizaciones para interpretar hallazgos sin usar modelos predictivos.

## Requisitos
- Python 3.10+
- Dependencias en `requirements.txt`

## Instalación
```bash
python -m venv .venv
# Windows
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Datos de entrada
Coloca las imágenes dentro de `data/`. El lector recorre subcarpetas de forma recursiva, por ejemplo:
```
data/
├── train_images/
└── test_images/
```

## Uso
```bash
python main.py
```

## Salidas generadas
- `preprocessed/` → imágenes normalizadas (512x512, canal verde, CLAHE)
- `frequency/spectrum/` y `frequency/filtered/` → espectro y filtros pasa-bajo/alto
- `morphology/images/` → Top-Hat blanco/negro, gradiente y máscaras
- `edges/` → Sobel, Prewitt, Roberts, Canny
- `reports\reporte_final.md` → resumen global
- `reports\analisis_morfologico.md` → detalle morfológico
- `reports\reporte_imagen_representativa.md` → mosaico de evolución de una imagen

> Nota: `data/` y las salidas están en `.gitignore` por tamaño.
