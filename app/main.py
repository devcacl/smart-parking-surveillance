import cv2
from app.camera.camera import Camera
from app.detection.plate_detector import PlateDetector
from app.detection.ocr import PlateOCR
import re

def main():
    camera = Camera(0)
    detector = PlateDetector()
    ocr = PlateOCR()

    last_plate = ""

    while True:
        frame = camera.get_frame()
        if frame is None:
            break

        plates = detector.detect(frame)

        for (x, y, w, h) in plates:
            roi = frame[y:y+h, x:x+w]
            text = ocr.read_plate(roi)

            if re.match(r'^[A-Z]{3}[0-9]{3}$', text):
                if text != last_plate:
                    print("🚗 PLACA DETECTADA:", text)
                    last_plate = text

                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
                cv2.putText(frame, text, (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("Smart Parking System", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()

