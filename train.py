import os
import subprocess
import sys

# ---------------- CONFIGURATION ----------------
# Point this to your Roboflow data.yaml
DATA_YAML_PATH = "yolov5/dataset/data.yaml" 

EPOCHS = 100
BATCH_SIZE = 16       
IMG_SIZE = 320
MODEL = "yolov5n.pt"
# -----------------------------------------------

def run_command(command):
    print(f"Running: {command}")
    subprocess.check_call(command, shell=True)

def main():
    if not os.path.exists("yolov5"):
        print("Cloning YOLOv5 repository...")
        run_command("git clone https://github.com/ultralytics/yolov5")
    
    print("Installing requirements...")
    run_command(f"{sys.executable} -m pip install -r yolov5/requirements.txt")

    abs_data_path = os.path.abspath(DATA_YAML_PATH)

    print(f"\nSTARTING TRAINING using config: {abs_data_path}")
    
    # ADDED "--workers 0" to fix the Windows crash
    cmd = (
        f"{sys.executable} yolov5/train.py "
        f"--img {IMG_SIZE} "
        f"--batch {BATCH_SIZE} "
        f"--epochs {EPOCHS} "
        f"--data \"{abs_data_path}\" "
        f"--weights {MODEL} "
        f"--workers 0 "   # <--- THIS IS THE KEY FIX
        f"--cache"
    )
    run_command(cmd)

if __name__ == "__main__":
    if not os.path.exists(DATA_YAML_PATH):
        print(f"Error: Could not find {DATA_YAML_PATH}")
    else:
        main()