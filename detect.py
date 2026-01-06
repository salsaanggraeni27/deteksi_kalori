import torch
import numpy as np
from PIL import Image
import os

MODEL_PATH = "best.pt"

CALORIE_DB = {
    "tempe": 34,
    "telur": 75,
    "tahu": 35,
    "nasi": 204,
    "ayam": 240
}

def detect_food(image_pil):
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Model YOLO tidak ditemukan (best.pt)")

    model = torch.hub.load(
        "yolov5",
        "custom",
        path=MODEL_PATH,
        source="local"
    )

    # Inferensi langsung dari PIL
    results = model(image_pil)

    detections = []
    total_calories = 0

    df = results.pandas().xyxy[0]

    # ==============================
    # 🔥 OVERRIDE LABEL YOLO
    # ==============================
    new_names = {}

    for i, row in df.iterrows():
        name = row["name"]
        conf = float(row["confidence"])
        calorie = CALORIE_DB.get(name, 0)

        total_calories += calorie

        # Simpan deteksi
        detections.append({
            "label": name,
            "confidence": conf,
            "calorie": calorie,
            "bbox": (
                int(row["xmin"]),
                int(row["ymin"]),
                int(row["xmax"]),
                int(row["ymax"])
            )
        })

        # 🔥 Label baru: KALORI (BUKAN CONFIDENCE)
        new_names[int(row["class"])] = f"{name.upper()} - {calorie} kcal"

    # GANTI LABEL YOLO
    results.names = new_names

    # Render ulang
    annotated_img = results.render()[0]

    output_image = Image.fromarray(annotated_img)

    return output_image, detections, total_calories
