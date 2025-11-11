from ultralytics import YOLO
import cv2

# Load model đã train
model = YOLO(r"E:\Cuoi_Ki_Thi_Giac_MayTinh\scripts\runs\detect\hand_gesture_model\weights\best.pt")

# Load ảnh test
img_path = r"E:\Cuoi_Ki_Thi_Giac_MayTinh\data\open_palm\open_palm_1.jpg"

results = model(img_path)   # Trả về list
result = results[0]         # Lấy kết quả đầu tiên

# Hiển thị ảnh với bounding box và label
result.show()
