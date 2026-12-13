import os
import sys
import zipfile
from datetime import datetime


def create_backup(source_dir: str, output_dir: str = "practice5") -> str:
    """Создает ZIP-архив проекта с датой и временем, исключая служебные папки."""
    if not os.path.exists(source_dir):
        raise FileNotFoundError(f"Ошибка: исходная папка '{source_dir}' не найдена.")

    excluded_dirs = {".git", ".venv", "__pycache__"}
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_name = f"backup_calculator_{timestamp}.zip"
    archive_path = os.path.join(output_dir, archive_name)

    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            dirs[:] = [d for d in dirs if d not in excluded_dirs]
            for file in files:
                if file.endswith((".pyc", ".zip")) or file == ".env":
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, source_dir)
                zipf.write(full_path, rel_path)

    return os.path.abspath(archive_path)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    try:
        created_path = create_backup(target)
        print(f"Резервная копия успешно создана: {created_path}")
    except FileNotFoundError as err:
        print(err)
