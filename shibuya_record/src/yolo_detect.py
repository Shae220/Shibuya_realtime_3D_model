from ultralytics import YOLO
import cv2
import csv

# --- set up parameters ---
VIDEO_PATH = 'shibuya_ffmpeg.mp4'  # local video
OUTPUT_PATH = 'shibuya_output.mp4'  # output video
CONF_THRESHOLD = 0.3  # confidence threshold
OUTPUT_CSV = 'shibuya_detect.csv'

# --- install YOLOv8 model（pretraining model） ---
model = YOLO('yolov8n.pt')  # small model, high speed,can also be changed to yolov8s.pt / yolov8m.pt

# --- open video ---
cap = cv2.VideoCapture(VIDEO_PATH)
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps    = cap.get(cv2.CAP_PROP_FPS)

# --- output video settings ---
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

# --- open csv file ---
with open(OUTPUT_CSV, mode='w', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(['frame_id', 'class', 'confidence', 'x1', 'y1', 'x2', 'y2'])

    frame_id = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # --- predict ---
        results = model(frame)[0]

        # --- traverse the detection results ---
        for box in results.boxes:
            cls_id = int(box.cls[0])
            conf   = float(box.conf[0])
            if conf < CONF_THRESHOLD:
                continue

            # YOLO COCO types：0=person, 2=car, 3=motorbike, etc.
            label = model.names[cls_id]
            if label not in ['person', 'car']:
                continue

            # frame
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            color = (0, 255, 0) if label=='person' else (0,0,255)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

            # write to csv
            writer.writerow([frame_id, label, f"{conf:.2f}", x1, y1, x2, y2])

        # --- write to output video ---
        out.write(frame)
        frame_id += 1

cap.release()
out.release()
cv2.destroyAllWindows()
print("video recognition completed！")
