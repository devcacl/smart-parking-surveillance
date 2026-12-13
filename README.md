# Smart Parking Surveillance

Desktop prototype that reads Colombian license plates from a webcam and logs each vehicle's entry and exit time in a local SQLite database.

## How it works

1. `app/camera` captures frames from the default webcam with OpenCV.
2. `app/detection/plate_detector.py` finds plate-shaped regions with classic computer vision: grayscale, Gaussian blur, Canny edges and contours filtered by aspect ratio (2.2–5.5) and minimum size.
3. `app/detection/ocr.py` binarizes each region and reads it with Tesseract, limited to `A–Z` and `0–9`.
4. `app/main.py` keeps only texts that match the Colombian private-car format `ABC123`.
5. `app/database/db.py` records the first sighting as an **entry** and the next one as an **exit**.

## Requirements

- Python 3.10+
- A webcam
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed on the system

## Run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

Press `Esc` to quit.

| Variable | Default | Purpose |
| --- | --- | --- |
| `TESSERACT_CMD` | `tesseract` on PATH | Full path to the Tesseract binary, e.g. `C:\Program Files\Tesseract-OCR\tesseract.exe` |
| `PARKING_DB_PATH` | `data/parking.db` | SQLite file for the entry/exit log (created on first run) |

## Limitations and next steps

- Contour-based detection is sensitive to lighting and angle; a trained detector (for example YOLOv8) would be more robust.
- `app/gui`, `app/logic/alerts.py` and `app/camera/stream.py` are placeholders for a desktop UI, alerts and network streams.
- Only the `ABC123` car format is accepted; motorcycle plates (`ABC12D`) are ignored.
