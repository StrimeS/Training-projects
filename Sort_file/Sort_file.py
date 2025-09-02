import os
import shutil

# Словарь категорий и расширений
EXT_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Archives": [".zip", ".rar", ".7z"],
    "Audio": [".mp3", ".wav"],
    "Video": [".mp4", ".mkv", ".avi"],
    "Code": [".py", ".js", ".html", ".css"],
}

def resolve_category(ext):
    """Определяем категорию по расширению"""
    for category, exts in EXT_MAP.items():
        if ext.lower() in exts:
            return category
    return "Others"

def sort_files(folder):
    """Сканируем папку и сортируем файлы"""
    if not os.path.exists(folder):
        print("Папка не найдена!")
        return

    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)

        if os.path.isfile(filepath):
            _, ext = os.path.splitext(filename)
            category = resolve_category(ext)
            target_folder = os.path.join(folder, category)

            os.makedirs(target_folder, exist_ok=True)
            shutil.move(filepath, os.path.join(target_folder, filename))
            print(f"{filename} -> {category}/")

    print("Сортировка завершена!")

def main():
    folder = input("Введите путь к папке для сортировки: ").strip()
    sort_files(folder)

if __name__ == "__main__":
    main()
