from ultralytics import YOLO

# 👉 Correct model load (license plate trained model)
model = YOLO("models/best.pt")

def detect_plate(image):
    results = model(image)

    for r in results:
        if r.boxes is not None:
            for box in r.boxes.xyxy:
                x1, y1, x2, y2 = map(int, box)
                return (x1, y1, x2, y2)

    return None