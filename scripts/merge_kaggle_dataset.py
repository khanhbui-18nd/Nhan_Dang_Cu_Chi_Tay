import os
import shutil
from pathlib import Path
import random

# === Cấu hình đường dẫn ===
# Lấy thư mục gốc của project (chứa thư mục 'data')
project_dir = os.path.dirname(os.path.dirname(__file__))
data_dir = os.path.join(project_dir, "data")

# Thư mục chứa dataset Kaggle sau khi giải nén
kaggle_dir = r"E:\archive"

# Các class cũ (đã có sẵn)
existing_classes = ["open_palm", "fist", "thumbs_up", "thumbs_down", "point"]

# Các class mới từ Kaggle
kaggle_classes = ["index_right", "index_left"]

# Các định dạng ảnh hợp lệ
valid_exts = {".jpg", ".jpeg", ".png"}


# === Hàm copy ảnh ===
def copy_images(src_folder, dest_folder):
    os.makedirs(dest_folder, exist_ok=True)
    copied = 0
    for f in os.listdir(src_folder):
        if Path(f).suffix.lower() in valid_exts:
            src = os.path.join(src_folder, f)
            new_name = f"kaggle_{random.randint(1000, 9999)}{Path(f).suffix.lower()}"
            dst = os.path.join(dest_folder, new_name)
            shutil.copy2(src, dst)
            copied += 1
    print(f"✅ Sao chép {copied} ảnh → {dest_folder}")


# === Bắt đầu copy ===
for cls in kaggle_classes:
    src = os.path.join(kaggle_dir, cls)
    dest = os.path.join(data_dir, cls)

    if not os.path.exists(src):
        print(f"⚠️ Không tìm thấy thư mục {src}, bỏ qua.")
        continue

    copy_images(src, dest)

print("\n🎯 Đã gộp dataset Kaggle vào thư mục data thành công!")
