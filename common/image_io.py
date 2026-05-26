import os

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif")


def iter_image_files(root_folder):
    for current_root, _, files in os.walk(root_folder):
        for filename in files:
            if filename.lower().endswith(IMAGE_EXTENSIONS):
                full_path = os.path.join(current_root, filename)
                relative_path = os.path.relpath(full_path, root_folder)
                yield full_path, relative_path


def ensure_parent_dir(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def reset_output_dir(path):
    os.makedirs(path, exist_ok=True)

