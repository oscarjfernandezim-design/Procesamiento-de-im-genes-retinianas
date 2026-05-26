import os
import cv2
import numpy as np
from common.image_io import iter_image_files, ensure_parent_dir
from common.image_io import reset_output_dir

FILTER_TYPES = ("lowpass_circle", "lowpass_square", "highpass_circle", "highpass_square")


def _normalize_to_uint8(image):
    image = np.asarray(image, dtype=np.float64)
    min_value = np.min(image)
    max_value = np.max(image)
    if max_value <= min_value:
        return np.zeros_like(image, dtype=np.uint8)
    scaled = (image - min_value) * 255.0 / (max_value - min_value)
    return np.uint8(np.clip(scaled, 0, 255))


def _spectrum_magnitude(image):
    fft = np.fft.fft2(image)
    fft_shifted = np.fft.fftshift(fft)
    magnitude = 20 * np.log(np.abs(fft_shifted) + 1.0)
    return fft, fft_shifted, magnitude


def _circular_mask(shape, radius, pass_type="low"):
    rows, cols = shape
    cy, cx = rows // 2, cols // 2
    y, x = np.ogrid[:rows, :cols]
    distance = (y - cy) ** 2 + (x - cx) ** 2
    low_mask = (distance <= radius ** 2).astype(np.float32)
    return low_mask if pass_type == "low" else 1.0 - low_mask


def _square_mask(shape, radius, pass_type="low"):
    rows, cols = shape
    cy, cx = rows // 2, cols // 2
    y, x = np.ogrid[:rows, :cols]
    low_mask = (np.maximum(np.abs(y - cy), np.abs(x - cx)) <= radius).astype(np.float32)
    return low_mask if pass_type == "low" else 1.0 - low_mask


def _apply_frequency_filter(image, mask):
    fft = np.fft.fft2(image)
    fft_shifted = np.fft.fftshift(fft)
    filtered_shifted = fft_shifted * mask
    filtered = np.fft.ifft2(np.fft.ifftshift(filtered_shifted))
    return np.real(filtered), filtered_shifted


def _frequency_metrics(image, radius):
    fft = np.fft.fft2(image)
    fft_shifted = np.fft.fftshift(fft)
    power = np.abs(fft_shifted) ** 2
    total_energy = float(np.sum(power))
    low_mask = _circular_mask(image.shape, radius, "low")
    low_energy = float(np.sum(power * low_mask))
    high_energy = max(total_energy - low_energy, 0.0)
    magnitude = 20 * np.log(np.abs(fft_shifted) + 1.0)
    return {
        "total_energy": total_energy,
        "low_energy_ratio": low_energy / total_energy if total_energy else 0.0,
        "high_energy_ratio": high_energy / total_energy if total_energy else 0.0,
        "mean_magnitude": float(np.mean(magnitude)),
    }


def analyze_frequency_image(input_path, output_folder, filename, radius=40):
    img = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"No se pudo leer la imagen: {input_path}")

    metrics = _frequency_metrics(img, radius)
    _, fft_shifted, magnitude = _spectrum_magnitude(img)
    spectrum_path = os.path.join(output_folder, "spectrum")
    os.makedirs(spectrum_path, exist_ok=True)
    ensure_parent_dir(os.path.join(spectrum_path, filename))
    cv2.imwrite(os.path.join(spectrum_path, filename), _normalize_to_uint8(magnitude))

    masks = {
        "lowpass_circle": _circular_mask(img.shape, radius, "low"),
        "lowpass_square": _square_mask(img.shape, radius, "low"),
        "highpass_circle": _circular_mask(img.shape, radius, "high"),
        "highpass_square": _square_mask(img.shape, radius, "high"),
    }

    filtered_root = os.path.join(output_folder, "filtered")
    for filter_name in FILTER_TYPES:
        filter_folder = os.path.join(filtered_root, filter_name)
        os.makedirs(filter_folder, exist_ok=True)
        filtered_image, _ = _apply_frequency_filter(img, masks[filter_name])
        ensure_parent_dir(os.path.join(filter_folder, filename))
        cv2.imwrite(os.path.join(filter_folder, filename), _normalize_to_uint8(filtered_image))

    metrics.update({"filename": filename, "relative_path": None})
    return metrics


def analyze_frequency_folder(input_folder="preprocessed", output_folder="frequency", radius=40):
    if not os.path.isdir(input_folder):
        raise FileNotFoundError(f"No existe la carpeta de entrada: {input_folder}")

    reset_output_dir(output_folder)

    results = []
    for input_path, relative_path in iter_image_files(input_folder):
        result = analyze_frequency_image(input_path, output_folder, relative_path, radius=radius)
        result["relative_path"] = relative_path.replace("\\", "/")
        results.append(result)

    print(f"Frequency analysis completed. {len(results)} images saved in {output_folder}.")
    return results


if __name__ == "__main__":
    analyze_frequency_folder()
