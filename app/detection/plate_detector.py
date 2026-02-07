import cv2

class PlateDetector:
    def detect(self, frame):
        plates = []

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blur, 100, 200)

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_TREE,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)
            aspect_ratio = w / float(h)

            if 2.2 < aspect_ratio < 5.5 and w > 120 and h > 30:
                plates.append((x, y, w, h))
        print(plates)
        return plates
        
    

