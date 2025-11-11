from roboflow import Roboflow
from ultralytics import YOLO

# === 1. Kết nối Roboflow ===
rf = Roboflow(api_key="3UKxiuuMSCyV1nQbWUGP")  # Thay bằng API key của bạn
project = rf.workspace("khanh18").project("hand-gesture-recognition-dpks9")
version = project.version(2)

# Download dataset YOLOv8
dataset = version.download("yolov8")

# === 2. Tạo model YOLOv8 nhỏ để train nhanh ===
model = YOLO("yolov8n.pt")  # yolov8n.pt là pre-trained model

# === 3. Huấn luyện model ===
model.train(
    data=dataset.location + "/data.yaml",
    epochs=50,
    imgsz=416,
    batch=16,
    name="hand_gesture_model",  # folder lưu kết quả trong runs/train/
)

# === 4. Export model (tùy chọn) ===
model.export(format="onnx")  # Hoặc "tflite" nếu muốn chạy offline
