from ultralytics import YOLO

# Load model đã train
model = YOLO(r"E:\Cuoi_Ki_Thi_Giac_MayTinh\scripts\runs\detect\hand_gesture_model\weights\best.pt")

# Đánh giá trên tập test
metrics = model.val()  # Trả về mAP, precision, recall, loss
print("Kết quả đánh giá model:")
print(metrics)
