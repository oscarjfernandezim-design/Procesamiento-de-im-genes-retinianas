import os
import cv2
import numpy as np
from skimage.filters import prewitt, roberts
from common.image_io import iter_image_files, ensure_parent_dir
from common.image_io import reset_output_dir

OPERATORS = ("sobel", "prewitt", "roberts", "canny")
EDGE_THRESHOLD = 25


def _normalize_to_uint8(image):
    max_value = np.max(image)
    if max_value <= 0:
        return np.zeros_like(image, dtype=np.uint8)
    return np.uint8(255 * image / max_value)


def detect_edges_image(input_path, output_base, filename):
    img = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"No se pudo leer la imagen: {input_path}")

    sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    sobel_mag = _normalize_to_uint8(np.hypot(sobelx, sobely))
    ensure_parent_dir(os.path.join(output_base, "sobel", filename))
    cv2.imwrite(os.path.join(output_base, "sobel", filename), sobel_mag)

    prewittx = prewitt(img, axis=0)
    prewitty = prewitt(img, axis=1)
    prewitt_mag = _normalize_to_uint8(np.hypot(prewittx, prewitty))
    ensure_parent_dir(os.path.join(output_base, "prewitt", filename))
    cv2.imwrite(os.path.join(output_base, "prewitt", filename), prewitt_mag)

    roberts_mag = _normalize_to_uint8(roberts(img))
    ensure_parent_dir(os.path.join(output_base, "roberts", filename))
    cv2.imwrite(os.path.join(output_base, "roberts", filename), roberts_mag)

    canny = cv2.Canny(img, threshold1=50, threshold2=150, apertureSize=3, L2gradient=True)
    ensure_parent_dir(os.path.join(output_base, "canny", filename))
    cv2.imwrite(os.path.join(output_base, "canny", filename), canny)

    return {
        "filename": os.path.basename(filename),
        "relative_path": None,
        "sobel_pixels": int(np.count_nonzero(sobel_mag > EDGE_THRESHOLD)),
        "prewitt_pixels": int(np.count_nonzero(prewitt_mag > EDGE_THRESHOLD)),
        "roberts_pixels": int(np.count_nonzero(roberts_mag > EDGE_THRESHOLD)),
        "canny_pixels": int(np.count_nonzero(canny)),
        "sobel_density": float(np.count_nonzero(sobel_mag > EDGE_THRESHOLD) / sobel_mag.size),
        "prewitt_density": float(np.count_nonzero(prewitt_mag > EDGE_THRESHOLD) / prewitt_mag.size),
        "roberts_density": float(np.count_nonzero(roberts_mag > EDGE_THRESHOLD) / roberts_mag.size),
        "canny_density": float(np.count_nonzero(canny) / canny.size),
    }


def detect_edges_folder(input_folder="preprocessed", output_base="edges"):
    if not os.path.isdir(input_folder):
        raise FileNotFoundError(f"No existe la carpeta de entrada: {input_folder}")

    reset_output_dir(output_base)
    for op in OPERATORS:
        os.makedirs(os.path.join(output_base, op), exist_ok=True)

    results = []
    for input_path, relative_path in iter_image_files(input_folder):
        result = detect_edges_image(input_path, output_base, relative_path)
        result["relative_path"] = relative_path.replace("\\", "/")
        results.append(result)

    print(f"Edge detection completed. {len(results)} images saved in {output_base}/[operator]/.")
    return results


if __name__ == "__main__":
    detect_edges_folder()
