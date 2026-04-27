#!/usr/bin/env python3
"""
PyTorch Faster R-CNN inference on a single image.
Run from the project root: python pytorch_model/inference.py
"""
import os
import time
import json
import platform
from PIL import Image, ImageDraw
import torch
import torchvision

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_DATA_DIR = os.path.join(PROJECT_ROOT, "sample_data")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "results")

CURRENT_OS = platform.system()


def generate_sample_image():
    os.makedirs(SAMPLE_DATA_DIR, exist_ok=True)
    img = Image.new("RGB", (640, 480), color="lightblue")
    draw = ImageDraw.Draw(img)
    draw.rectangle([100, 100, 300, 300], fill="red", outline="black", width=3)
    draw.ellipse([400, 150, 600, 350], fill="green", outline="black", width=3)
    path = os.path.join(SAMPLE_DATA_DIR, "test_image.jpg")
    img.save(path)
    print(f"Sample image saved: {path}")
    return path


def load_model():
    print("Loading PyTorch Faster R-CNN (ResNet-50 FPN, COCO pretrained)...")
    model = torchvision.models.detection.fasterrcnn_resnet50_fpn(pretrained=True)
    model.eval()

    if torch.cuda.is_available():
        device = "cuda"
    elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"

    model.to(device)
    print(f"Model loaded on: {device}")
    return model, device


def run_inference(model, image_path, device, confidence_threshold=0.5):
    image = Image.open(image_path).convert("RGB")
    tensor = torchvision.transforms.ToTensor()(image).unsqueeze(0).to(device)

    start = time.time()
    with torch.no_grad():
        predictions = model(tensor)
    elapsed = time.time() - start

    scores = predictions[0]["scores"].cpu().numpy()
    num_detections = int((scores > confidence_threshold).sum())

    return {
        "detections": num_detections,
        "inference_time_s": round(elapsed, 3),
        "fps": round(1.0 / elapsed, 2),
        "device": device,
        "platform": CURRENT_OS,
    }


def main():
    print("=" * 50)
    print("PyTorch Faster R-CNN — Object Detection Demo")
    print(f"Platform: {CURRENT_OS}")
    print("=" * 50)

    image_path = os.path.join(SAMPLE_DATA_DIR, "test_image.jpg")
    if not os.path.exists(image_path):
        image_path = generate_sample_image()

    model, device = load_model()

    print("\nRunning inference...")
    results = run_inference(model, image_path, device)

    print(f"\nResults:")
    print(f"  Detections:     {results['detections']}")
    print(f"  Inference time: {results['inference_time_s']} s")
    print(f"  FPS:            {results['fps']}")
    print(f"  Device:         {results['device']}")

    os.makedirs(RESULTS_DIR, exist_ok=True)
    out_path = os.path.join(RESULTS_DIR, "pytorch_inference_results.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved: {out_path}")


if __name__ == "__main__":
    main()
