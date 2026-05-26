import os
import cv2
import numpy as np
from common.image_io import iter_image_files, ensure_parent_dir
from common.image_io import reset_output_dir

def histogram_stats(img):
    hist = cv2.calcHist([img], [0], None, [256], [0, 256])
    total = hist.sum()
    if total == 0:
        return 0.0, 0.0, 0.0, 0.0

    p = hist.ravel() / total
    values = np.arange(256)
    mean = np.sum(values * p)
    variance = np.sum(((values - mean) ** 2) * p)
    std = np.sqrt(variance)
    skew = np.sum(((values - mean) ** 3) * p) / (std ** 3 + 1e-8)
    kurt = np.sum(((values - mean) ** 4) * p) / (std ** 4 + 1e-8) - 3
    return mean, variance, skew, kurt


def preprocess_image(input_path, output_path):
    img = cv2.imread(input_path)
    if img is None:
        raise ValueError(f"No se pudo leer la imagen: {input_path}")

    img_resized = cv2.resize(img, (512, 512), interpolation=cv2.INTER_LINEAR)
    green = img_resized[:, :, 1]

    mean, var, skew, kurt = histogram_stats(green)
    print(f"{os.path.basename(input_path)}: mean={mean:.2f}, var={var:.2f}, skew={skew:.2f}, kurt={kurt:.2f}")

    sigma = 1.0
    ksize = int(np.ceil(3 * sigma) * 2 + 1)
    green_blur = cv2.GaussianBlur(green, (ksize, ksize), sigma)

    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    green_clahe = clahe.apply(green_blur)

    ensure_parent_dir(output_path)
    cv2.imwrite(output_path, green_clahe)
    return {
        "filename": os.path.basename(input_path),
        "relative_path": None,
        "mean": float(mean),
        "variance": float(var),
        "skewness": float(skew),
        "kurtosis": float(kurt),
    }


def preprocess_folder(source_folder="data", output_folder="preprocessed"):
    if not os.path.isdir(source_folder):
        raise FileNotFoundError(f"No existe la carpeta de entrada: {source_folder}")

    reset_output_dir(output_folder)

    results = []
    for input_path, relative_path in iter_image_files(source_folder):
        output_path = os.path.join(output_folder, relative_path)
        result = preprocess_image(input_path, output_path)
        result["relative_path"] = relative_path.replace("\\", "/")
        results.append(result)

    print(f"Preprocessing complete. {len(results)} images saved to {output_folder}")
    return results


if __name__ == "__main__":
    preprocess_folder()
