import cv2
import re
from app.camera.camera import Camera
from app.detection.plate_detector import PlateDetector
from app.detection.ocr import PlateOCR
from app.database.db import init_db, register_entry, register_exit

def main():
    init_db()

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
            plate_text = ocr.read_plate(roi)

            if re.match(r'^[A-Z]{3}[0-9]{3}$', plate_text):
                if plate_text != last_plate:
                    action = register_entry(plate_text)

                    if action is None:
                        action = register_exit(plate_text)

                    print(f"🚗 {plate_text} → {action}")
                    last_plate = plate_text

                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
                cv2.putText(frame, plate_text, (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("Smart Parking Surveillance", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()