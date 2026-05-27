import cv2

def draw_bbox(image, box):
    if box is None:
        return image
    
    x1, y1, x2, y2 = box
    cv2.rectangle(image, (x1,y1), (x2,y2), (0,255,0), 2)
    return image