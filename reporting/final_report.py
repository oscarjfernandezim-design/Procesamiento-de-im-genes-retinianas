import os
from collections import Counter


def _section_title(title):
    return f"## {title}\n"


def _table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def _fmt(value, digits=4):
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def _summary_rows(items, columns):
    rows = []
    for item in items:
        rows.append([_fmt(item.get(column, "")) for column in columns])
    return rows


def write_final_report(
    report_path,
    source_folder,
    preprocess_results,
    frequency_results,
    morphology_results,
    edge_results,
    resize_size=512,
):
    os.makedirs(os.path.dirname(report_path), exist_ok=True)

    total_images = len(preprocess_results)
    class_counts = Counter(item["classification"] for item in morphology_results)
    split_counts = Counter((item.get("relative_path", "").split("/", 1)[0] or "raiz") for item in preprocess_results)

    lines = []
    lines.append("# Reporte final de análisis de imágenes")
    lines.append("")
    lines.append("## Metodología resumida")
    lines.append(
        f"El flujo procesa imágenes desde `{source_folder}`, las normaliza a `{resize_size}x{resize_size}`, "
        "extrae el canal verde, aplica análisis en frecuencia, morfología matemática y detección de bordes."
    )
    lines.append(
        "El objetivo es resaltar estructuras retinianas relevantes y generar evidencia visual y cuantitativa "
        "para interpretar posibles lesiones."
    )
    lines.append("")
    lines.append(_section_title("Resumen general"))
    lines.append(f"- Imágenes analizadas: **{total_images}**")
    lines.append(f"- Imágenes con análisis frecuencial: **{len(frequency_results)}**")
    lines.append(f"- Imágenes con análisis morfológico: **{len(morphology_results)}**")
    lines.append(f"- Imágenes con detección de bordes: **{len(edge_results)}**")
    lines.append("- Reducción de complejidad: **resize a 512x512** antes de análisis")
    if split_counts:
        lines.append("- Distribución por carpeta:")
        for label, count in split_counts.items():
            lines.append(f"  - `{label}`: **{count}**")
    lines.append("")
    lines.append(_section_title("Clasificación morfológica"))
    if class_counts:
        for label, count in class_counts.items():
            lines.append(f"- {label}: **{count}**")
    else:
        lines.append("- Sin resultados")
    lines.append("")

    if preprocess_results:
        lines.append(_section_title("Preprocesamiento"))
        lines.append(
            _table(
                ["Ruta", "Imagen", "Media", "Varianza", "Asimetría", "Curtosis"],
                _summary_rows(
                    preprocess_results,
                    ["relative_path", "filename", "mean", "variance", "skewness", "kurtosis"],
                ),
            )
        )
        lines.append("")

    if frequency_results:
        lines.append(_section_title("Análisis en frecuencia"))
        lines.append(
            _table(
                ["Ruta", "Imagen", "Energía total", "Baja freq.", "Alta freq.", "Magnitud media"],
                _summary_rows(
                    frequency_results,
                    ["relative_path", "filename", "total_energy", "low_energy_ratio", "high_energy_ratio", "mean_magnitude"],
                ),
            )
        )
        lines.append("")

    if morphology_results:
        lines.append(_section_title("Morfología matemática"))
        lines.append(
            _table(
                [
                    "Ruta",
                    "Imagen",
                    "Candidatos claros",
                    "Candidatos oscuros",
                    "Área clara",
                    "Área oscura",
                    "Área máx. clara",
                    "Área máx. oscura",
                    "Densidad clara",
                    "Densidad oscura",
                    "Confianza",
                    "Clasificación",
                ],
                [
                    [
                        item["relative_path"],
                        item["filename"],
                        _fmt(item["white_candidates"]),
                        _fmt(item["black_candidates"]),
                        _fmt(item["white_area"]),
                        _fmt(item["black_area"]),
                        _fmt(item["white_largest_area"]),
                        _fmt(item["black_largest_area"]),
                        _fmt(item["white_component_density"]),
                        _fmt(item["black_component_density"]),
                        _fmt(item.get("confidence", 0.0)),
                        item["classification"],
                    ]
                    for item in morphology_results
                ],
            )
        )
        lines.append("")

    if edge_results:
        lines.append(_section_title("Detección de bordes"))
        lines.append(
            _table(
                ["Ruta", "Imagen", "Sobel", "Prewitt", "Roberts", "Canny"],
                [
                    [
                        item["relative_path"],
                        item["filename"],
                        _fmt(item["sobel_density"]),
                        _fmt(item["prewitt_density"]),
                        _fmt(item["roberts_density"]),
                        _fmt(item["canny_density"]),
                    ]
                    for item in edge_results
                ],
            )
        )
        lines.append("")

    lines.append("## Interpretación")
    lines.append(
        "Las etapas espaciales y morfológicas permiten distinguir cambios locales de intensidad, separar estructuras "
        "pequeñas según su brillo y forma, y comparar la densidad de bordes entre imágenes. Esto es suficiente para "
        "una práctica de procesamiento de imágenes centrada en detección y análisis, sin introducir un modelo predictivo."
    )

    with open(report_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))

