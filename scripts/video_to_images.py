import cv2
import os

# Thư mục chứa video và ảnh đầu ra
video_dir = r"E:\Cuoi_Ki_Thi_Giac_MayTinh\videos"
output_dir = r"E:\Cuoi_Ki_Thi_Giac_MayTinh\data"

# Danh sách cử chỉ tương ứng với video
gestures = ["open_palm", "fist", "thumbs_up", "thumbs_down", "point"]

# Số lượng ảnh muốn trích xuất mỗi video (tùy chọn)
frames_to_extract = 60

for gesture in gestures:
    video_path = os.path.join(video_dir, f"{gesture}.mp4")
    gesture_dir = os.path.join(output_dir, gesture)
    os.makedirs(gesture_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    step = max(1, total_frames // frames_to_extract)
    count = 0
    frame_id = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_id % step == 0:
            img_path = os.path.join(gesture_dir, f"{gesture}_{count}.jpg")
            cv2.imwrite(img_path, frame)
            print(f"Saved {img_path}")
            count += 1

        frame_id += 1

    cap.release()
    print(f"✅ Done extracting {count} images for {gesture}")
