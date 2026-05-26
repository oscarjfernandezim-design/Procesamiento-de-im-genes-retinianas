import os

import cv2
import matplotlib.pyplot as plt
import numpy as np


def _select_representative_image(morphology_results):
    if morphology_results:
        return max(
            morphology_results,
            key=lambda item: (
                item.get("confidence", 0.0),
                item.get("white_area", 0) + item.get("black_area", 0),
                item.get("white_candidates", 0) + item.get("black_candidates", 0),
            ),
        )
    return None


def _read_image(path, grayscale=False):
    flag = cv2.IMREAD_GRAYSCALE if grayscale else cv2.IMREAD_COLOR
    image = cv2.imread(path, flag)
    if image is None:
        return None
    if not grayscale:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    return image


def _resolve_image_path(root, relative_path, *parts):
    return os.path.join(root, *parts, relative_path)


def _find_existing_path(*candidates):
    for candidate in candidates:
        if candidate and os.path.isfile(candidate):
            return candidate
    return None


def _resolve_with_fallback(root, relative_path, *parts):
    direct = _resolve_image_path(root, relative_path, *parts)
    basename = os.path.basename(relative_path)
    basename_candidate = os.path.join(root, *parts, basename)
    recursive_candidate = None
    search_root = os.path.join(root, *parts)
    if os.path.isdir(search_root):
        for current_root, _, files in os.walk(search_root):
            if basename in files:
                recursive_candidate = os.path.join(current_root, basename)
                break
    return _find_existing_path(direct, basename_candidate, recursive_candidate)


def _make_figure_panel(output_path, panels):
    cols = 4
    rows = int(np.ceil(len(panels) / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(4 * cols, 4 * rows))
    axes = np.atleast_1d(axes).ravel()

    for ax, panel in zip(axes, panels):
        image = panel["image"]
        title = panel["title"]
        cmap = panel.get("cmap")
        if image is None:
            ax.text(0.5, 0.5, "No disponible", ha="center", va="center")
            ax.set_axis_off()
            ax.set_title(title)
            continue

        ax.imshow(image, cmap=cmap)
        ax.set_title(title, fontsize=9)
        ax.set_axis_off()

    for ax in axes[len(panels):]:
        ax.set_axis_off()

    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def write_image_report(
    report_path,
    source_folder,
    preprocess_results,
    frequency_results,
    morphology_results,
    edge_results,
    output_roots=None,
):
    output_roots = output_roots or {
        "preprocessed": "preprocessed",
        "frequency": "frequency",
        "morphology": "morphology",
        "edges": "edges",
    }

    selected = _select_representative_image(morphology_results) or (
        preprocess_results[0] if preprocess_results else None
    )
    if not selected:
        return None

    relative_path = selected["relative_path"]
    stem, _ = os.path.splitext(relative_path)

    frequency_item = next((item for item in frequency_results if item["relative_path"] == relative_path), None)
    edge_item = next((item for item in edge_results if item["relative_path"] == relative_path), None)
    morphology_item = next((item for item in morphology_results if item["relative_path"] == relative_path), None)
    preprocess_item = next((item for item in preprocess_results if item["relative_path"] == relative_path), None)

    image_root = os.path.dirname(report_path)
    assets_dir = os.path.join(image_root, "assets")
    os.makedirs(assets_dir, exist_ok=True)
    figure_name = f"evolucion_{stem.replace(os.sep, '_')}.png"
    figure_path = os.path.join(assets_dir, figure_name)

    panels = [
        {
            "title": "Original",
            "image": _read_image(_resolve_with_fallback(output_roots["preprocessed"], relative_path)),
            "cmap": None,
        },
        {
            "title": "Espectro",
            "image": _read_image(_resolve_with_fallback(output_roots["frequency"], relative_path, "spectrum"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Pasa-bajos circular",
            "image": _read_image(_resolve_with_fallback(output_roots["frequency"], relative_path, "filtered", "lowpass_circle"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Pasa-altos circular",
            "image": _read_image(_resolve_with_fallback(output_roots["frequency"], relative_path, "filtered", "highpass_circle"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Top-Hat blanco",
            "image": _read_image(_resolve_with_fallback(output_roots["morphology"], f"{stem}.png", "images", "white_tophat"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Top-Hat negro",
            "image": _read_image(_resolve_with_fallback(output_roots["morphology"], f"{stem}.png", "images", "black_tophat"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Gradiente",
            "image": _read_image(_resolve_with_fallback(output_roots["morphology"], f"{stem}.png", "images", "gradient"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Máscara blanca",
            "image": _read_image(_resolve_with_fallback(output_roots["morphology"], f"white_{stem}.png", "images", "masks"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Máscara negra",
            "image": _read_image(_resolve_with_fallback(output_roots["morphology"], f"black_{stem}.png", "images", "masks"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Sobel",
            "image": _read_image(_resolve_with_fallback(output_roots["edges"], relative_path, "sobel"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Prewitt",
            "image": _read_image(_resolve_with_fallback(output_roots["edges"], relative_path, "prewitt"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Roberts",
            "image": _read_image(_resolve_with_fallback(output_roots["edges"], relative_path, "roberts"), grayscale=True),
            "cmap": "gray",
        },
        {
            "title": "Canny",
            "image": _read_image(_resolve_with_fallback(output_roots["edges"], relative_path, "canny"), grayscale=True),
            "cmap": "gray",
        },
    ]
    _make_figure_panel(figure_path, panels)

    lines = []
    lines.append("# Reporte de una imagen representativa")
    lines.append("")
    lines.append("## Imagen seleccionada")
    lines.append(f"- Ruta original: `{relative_path}`")
    lines.append(f"- Carpeta base: `{source_folder}`")
    if morphology_item:
        lines.append(f"- Clasificación morfológica: **{morphology_item['classification']}**")
        lines.append(f"- Confianza: **{morphology_item.get('confidence', 0.0):.4f}**")
    lines.append("")
    lines.append(f"![Evolución de la imagen](assets/{figure_name})")
    lines.append("")
    lines.append("## Métricas de la imagen")
    if preprocess_item:
        lines.append(f"- Media: **{preprocess_item['mean']:.4f}**")
        lines.append(f"- Varianza: **{preprocess_item['variance']:.4f}**")
        lines.append(f"- Asimetría: **{preprocess_item['skewness']:.4f}**")
        lines.append(f"- Curtosis: **{preprocess_item['kurtosis']:.4f}**")
    if frequency_item:
        lines.append(f"- Energía total: **{frequency_item['total_energy']:.4f}**")
        lines.append(f"- Energía baja frecuencia: **{frequency_item['low_energy_ratio']:.4f}**")
        lines.append(f"- Energía alta frecuencia: **{frequency_item['high_energy_ratio']:.4f}**")
    if morphology_item:
        lines.append(f"- Candidatos claros: **{morphology_item['white_candidates']}**")
        lines.append(f"- Candidatos oscuros: **{morphology_item['black_candidates']}**")
        lines.append(f"- Área clara: **{morphology_item['white_area']}**")
        lines.append(f"- Área oscura: **{morphology_item['black_area']}**")
    if edge_item:
        lines.append(f"- Densidad Sobel: **{edge_item['sobel_density']:.4f}**")
        lines.append(f"- Densidad Prewitt: **{edge_item['prewitt_density']:.4f}**")
        lines.append(f"- Densidad Roberts: **{edge_item['roberts_density']:.4f}**")
        lines.append(f"- Densidad Canny: **{edge_item['canny_density']:.4f}**")

    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))

    return relative_path
