import cv2
import sys


class Camera:
    def __init__(self, index=0, backends=None):
        self.cap = None

        if backends is None:
            if sys.platform.startswith("win"):
                backends = [cv2.CAP_DSHOW, cv2.CAP_MSMF, cv2.CAP_ANY]
            else:
                backends = [cv2.CAP_V4L2, cv2.CAP_ANY]

        last_error = None
        for backend in backends:
            cap = cv2.VideoCapture(index, backend)
            if cap.isOpened():
                ret, _ = cap.read()
                if ret:
                    self.cap = cap
                    break
                last_error = f"Backend abierto pero sin frames (backend={backend})"
            else:
                last_error = f"No se pudo abrir (backend={backend})"

        if self.cap is None:
            raise RuntimeError(
                f"No se pudo abrir la camara. {last_error}"
            )

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame

    def release(self):
        if self.cap is not None:
            self.cap.release()
