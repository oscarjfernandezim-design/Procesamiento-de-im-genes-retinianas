import os
from collections import Counter

import cv2
import numpy as np
from common.image_io import iter_image_files, ensure_parent_dir, reset_output_dir

DEFAULT_RADIUS = 6
PAPILLA_RADIUS = 30
RETINA_BG_THRESHOLD = 12
WHITE_PERCENTILE = 99.6
BLACK_PERCENTILE = 99.2
WHITE_AREA_MIN = 20
BLACK_AREA_MIN = 5
WHITE_AREA_MAX = 1500
BLACK_AREA_MAX = 300
DOMINANCE_RATIO = 1.35


def _ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def _structuring_element(radius):
    size = radius * 2 + 1
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))


def _otsu_mask(image):
    _, mask = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return mask


def _opening(mask, radius=3):
    kernel = _structuring_element(radius)
    return cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)


def _closing(mask, radius=3):
    kernel = _structuring_element(radius)
    return cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)


def _retina_mask(image):
    mask = np.where(image > RETINA_BG_THRESHOLD, 255, 0).astype(np.uint8)
    mask = _closing(mask, radius=5)
    mask = _opening(mask, radius=5)
    return mask


def _component_stats(mask):
    num_labels, _, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)
    components = []
    for label in range(1, num_labels):
        x = int(stats[label, cv2.CC_STAT_LEFT])
        y = int(stats[label, cv2.CC_STAT_TOP])
        w = int(stats[label, cv2.CC_STAT_WIDTH])
        h = int(stats[label, cv2.CC_STAT_HEIGHT])
        area = int(stats[label, cv2.CC_STAT_AREA])
        if area <= 0:
            continue
        aspect_ratio = max(w, h) / max(1, min(w, h))
        components.append(
            {
                "label": label,
                "area": area,
                "bbox": (x, y, w, h),
                "centroid": (float(centroids[label][0]), float(centroids[label][1])),
                "aspect_ratio": float(aspect_ratio),
            }
        )
    return components


def _largest_component_mask(mask):
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    if num_labels <= 1:
        return np.zeros_like(mask, dtype=np.uint8), None

    areas = stats[1:, cv2.CC_STAT_AREA]
    label = int(np.argmax(areas)) + 1
    largest = np.zeros_like(mask, dtype=np.uint8)
    largest[labels == label] = 255
    return largest, int(stats[label, cv2.CC_STAT_AREA])


def _threshold_candidates(image, percentile, minimum_sigma=2.0):
    mean = float(np.mean(image))
    std = float(np.std(image))
    threshold = max(float(np.percentile(image, percentile)), mean + minimum_sigma * std)
    return np.where(image >= threshold, 255, 0).astype(np.uint8), threshold


def _filter_components_by_shape(mask, area_min, area_max, exclude_border=True):
    components = []
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    height, width = mask.shape
    filtered = np.zeros_like(mask, dtype=np.uint8)
    for label in range(1, num_labels):
        x = int(stats[label, cv2.CC_STAT_LEFT])
        y = int(stats[label, cv2.CC_STAT_TOP])
        w = int(stats[label, cv2.CC_STAT_WIDTH])
        h = int(stats[label, cv2.CC_STAT_HEIGHT])
        area = int(stats[label, cv2.CC_STAT_AREA])
        if area < area_min or area > area_max:
            continue
        if exclude_border and (x <= 1 or y <= 1 or x + w >= width - 2 or y + h >= height - 2):
            continue
        aspect_ratio = max(w, h) / max(1, min(w, h))
        if aspect_ratio > 3.0:
            continue
        filtered[labels == label] = 255
        components.append(
            {
                "label": label,
                "area": area,
                "bbox": (x, y, w, h),
                "aspect_ratio": float(aspect_ratio),
            }
        )
    return filtered, components


def _normalize_to_uint8(image):
    image = np.asarray(image, dtype=np.float64)
    min_value = np.min(image)
    max_value = np.max(image)
    if max_value <= min_value:
        return np.zeros_like(image, dtype=np.uint8)
    scaled = (image - min_value) * 255.0 / (max_value - min_value)
    return np.uint8(np.clip(scaled, 0, 255))


def analyze_morphology_image(input_path, output_root, relative_path, radius=DEFAULT_RADIUS):
    img = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"No se pudo leer la imagen: {input_path}")

    filename = os.path.basename(relative_path)
    stem, _ = os.path.splitext(relative_path)

    kernel = _structuring_element(radius)
    white_tophat = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, kernel)
    black_tophat = cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, kernel)
    gradient = cv2.morphologyEx(img, cv2.MORPH_GRADIENT, kernel)

    retina_mask = _retina_mask(img)

    white_mask, white_threshold = _threshold_candidates(white_tophat, WHITE_PERCENTILE, minimum_sigma=2.0)
    black_mask, black_threshold = _threshold_candidates(black_tophat, BLACK_PERCENTILE, minimum_sigma=1.8)
    white_mask = cv2.bitwise_and(white_mask, retina_mask)
    black_mask = cv2.bitwise_and(black_mask, retina_mask)
    white_mask = _opening(white_mask, radius=1)
    white_mask = _closing(white_mask, radius=1)
    black_mask = _opening(black_mask, radius=1)
    black_mask = _closing(black_mask, radius=1)

    papilla_kernel = _structuring_element(PAPILLA_RADIUS)
    papilla_base = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, papilla_kernel)
    papilla_mask = _otsu_mask(papilla_base)
    papilla_mask, _ = _largest_component_mask(papilla_mask)
    papilla_mask = cv2.bitwise_and(papilla_mask, retina_mask)

    if np.any(papilla_mask):
        white_mask = cv2.bitwise_and(white_mask, cv2.bitwise_not(papilla_mask))

    white_mask, white_components = _filter_components_by_shape(white_mask, WHITE_AREA_MIN, WHITE_AREA_MAX)
    black_mask, black_components = _filter_components_by_shape(black_mask, BLACK_AREA_MIN, BLACK_AREA_MAX)
    white_total_area = int(sum(c["area"] for c in white_components))
    black_total_area = int(sum(c["area"] for c in black_components))
    white_largest_area = int(max([c["area"] for c in white_components], default=0))
    black_largest_area = int(max([c["area"] for c in black_components], default=0))

    white_density = float(white_total_area / white_mask.size)
    black_density = float(black_total_area / black_mask.size)

    if white_density < 0.00025 and black_density < 0.00025:
        classification = "sin lesiones evidentes"
    elif white_density >= black_density * DOMINANCE_RATIO and white_density >= 0.00035:
        classification = "posibles exudados"
    elif black_density >= white_density * DOMINANCE_RATIO and black_density >= 0.00020:
        classification = "posibles microaneurismas o hemorragias"
    elif white_density >= 0.00035 and black_density >= 0.00020:
        classification = "hallazgos mixtos"
    else:
        classification = "lesiones leves o indeterminadas"

    confidence = max(0.0, min(1.0, abs(white_density - black_density) / (white_density + black_density + 1e-8)))

    image_root = os.path.join(output_root, "images")
    white_root = os.path.join(image_root, "white_tophat")
    black_root = os.path.join(image_root, "black_tophat")
    gradient_root = os.path.join(image_root, "gradient")
    masks_root = os.path.join(image_root, "masks")
    for folder in (white_root, black_root, gradient_root, masks_root):
        _ensure_dir(folder)

    white_path = os.path.join(white_root, f"{stem}.png")
    black_path = os.path.join(black_root, f"{stem}.png")
    gradient_path = os.path.join(gradient_root, f"{stem}.png")
    white_mask_path = os.path.join(masks_root, f"white_{stem}.png")
    black_mask_path = os.path.join(masks_root, f"black_{stem}.png")
    papilla_mask_path = os.path.join(masks_root, f"papilla_{stem}.png")
    for path in (white_path, black_path, gradient_path, white_mask_path, black_mask_path, papilla_mask_path):
        ensure_parent_dir(path)

    cv2.imwrite(white_path, _normalize_to_uint8(white_tophat))
    cv2.imwrite(black_path, _normalize_to_uint8(black_tophat))
    cv2.imwrite(gradient_path, _normalize_to_uint8(gradient))
    cv2.imwrite(white_mask_path, white_mask)
    cv2.imwrite(black_mask_path, black_mask)
    cv2.imwrite(papilla_mask_path, papilla_mask)

    return {
        "filename": filename,
        "relative_path": relative_path.replace("\\", "/"),
        "white_candidates": len(white_components),
        "black_candidates": len(black_components),
        "white_area": white_total_area,
        "black_area": black_total_area,
        "white_largest_area": white_largest_area,
        "black_largest_area": black_largest_area,
        "white_component_density": white_density,
        "black_component_density": black_density,
        "white_threshold": float(white_threshold),
        "black_threshold": float(black_threshold),
        "confidence": float(confidence),
        "classification": classification,
    }


def _write_report(report_path, source_folder, output_root, results, radius):
    total = len(results)
    class_counts = Counter(r["classification"] for r in results)
    lines = []
    lines.append("# Reporte de análisis de imágenes\n")
    lines.append("## 5.5 Morfología Matemática\n")
    lines.append(
        "Este reporte resume el análisis morfológico aplicado a las imágenes de `data` "
        "usando Top-Hat blanco, Top-Hat negro, gradiente morfológico y umbralización de Otsu.\n"
    )
    lines.append(f"- Carpeta de entrada: `{source_folder}`")
    lines.append(f"- Radio del elemento estructurante: `{radius}px`")
    lines.append(f"- Salida de imágenes: `{os.path.join(output_root, 'images')}`\n")
    lines.append("### Resumen")
    lines.append(f"- Imágenes analizadas: **{total}**")
    for label, count in class_counts.items():
        lines.append(f"- {label}: **{count}**")
    lines.append("\n### Resultados por imagen")
    lines.append("| Imagen | Candidatos claros | Candidatos oscuros | Umbral claro | Umbral oscuro | Clasificación |")
    lines.append("|---|---:|---:|---:|---:|---|")
    if results:
        for row in results:
            lines.append(
                f"| {row['filename']} | {row['white_candidates']} | {row['black_candidates']} | "
                f"{row['white_threshold']:.2f} | {row['black_threshold']:.2f} | {row['classification']} |"
            )
    else:
        lines.append("| - | 0 | 0 | sin imágenes para analizar |")

    lines.append("\n### Interpretación")
    lines.append(
        "Las regiones brillantes pequeñas se asocian a posibles exudados; las regiones oscuras pequeñas "
        "se asocian a posibles microaneurismas o hemorragias. La clasificación es heurística y sirve como "
        "apoyo exploratorio, no como diagnóstico clínico.\n"
    )

    _ensure_dir(os.path.dirname(report_path))
    with open(report_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def analyze_morphology_folder(
    input_folder="preprocessed",
    output_root="morphology",
    report_path=os.path.join("reports", "analisis_morfologico.md"),
    radius=DEFAULT_RADIUS,
):
    if not os.path.isdir(input_folder):
        raise FileNotFoundError(f"No existe la carpeta de entrada: {input_folder}")

    reset_output_dir(output_root)

    results = []
    for input_path, relative_path in iter_image_files(input_folder):
        results.append(analyze_morphology_image(input_path, output_root, relative_path, radius=radius))

    _write_report(report_path, input_folder, output_root, results, radius)
    print(f"Morphology analysis completed. {len(results)} images processed.")
    print(f"Report saved to {report_path}")
    return results


if __name__ == "__main__":
    analyze_morphology_folder()
