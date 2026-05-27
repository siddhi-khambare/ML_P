def extract_plate(image, box):
    if box is None:
        return None

    x1, y1, x2, y2 = box

    # 👉 Ensure coordinates are within image bounds
    h, w = image.shape[:2]

    x1 = max(0, x1)
    y1 = max(0, y1)
    x2 = min(w, x2)
    y2 = min(h, y2)

    # 👉 Avoid invalid crop
    if x2 <= x1 or y2 <= y1:
        return None

    plate = image[y1:y2, x1:x2]

    # 👉 Check empty result
    if plate.size == 0:
        return None

    return plate