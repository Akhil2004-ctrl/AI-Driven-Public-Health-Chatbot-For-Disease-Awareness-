import cv2

def scan_face():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    cam.release()
    return "Face scanned for awareness only"
