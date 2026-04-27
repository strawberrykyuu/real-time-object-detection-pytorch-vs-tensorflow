# Comparative Study of PyTorch and TensorFlow in Real-Time Object Detection

A systematic benchmark comparing PyTorch and TensorFlow across two popular object detection architectures — Faster R-CNN and SSD MobileNet V2 — evaluated on inference speed, FPS, memory usage, and detection accuracy (mAP).

---

## Overview

This project implements and benchmarks two state-of-the-art object detection models under two major deep learning frameworks:

| Framework   | Model            | Backbone          |
|-------------|------------------|-------------------|
| PyTorch     | Faster R-CNN     | ResNet-50 FPN     |
| PyTorch     | SSD MobileNet V2 | MobileNet V2      |
| TensorFlow  | Faster R-CNN     | ResNet-50         |
| TensorFlow  | SSD MobileNet V2 | MobileNet V2      |

All models are evaluated on COCO-pretrained weights to ensure a fair comparison.

---

## Objective

- Compare inference latency and throughput (FPS) between PyTorch and TensorFlow
- Measure GPU/CPU memory consumption per framework
- Evaluate detection accuracy (mAP) under identical conditions
- Provide a REST API to serve and visualize benchmark results

---

## Results

### Faster R-CNN

| Metric           | PyTorch     | TensorFlow  |
|------------------|-------------|-------------|
| mAP (COCO)       | 37.0        | 37.0        |
| Inference time   | 841 ms      | 4151 ms     |
| FPS              | 1.2         | 0.24        |
| Memory usage     | 2.1 GB      | 2.8 GB      |

### SSD MobileNet V2

| Metric           | PyTorch     | TensorFlow  |
|------------------|-------------|-------------|
| mAP (COCO)       | 19.3        | 18.2        |
| Inference time   | 168 ms      | 290 ms      |
| FPS              | 6.0         | 3.4         |
| Memory usage     | 0.8 GB      | 1.2 GB      |

### Framework Overview

| Metric             | PyTorch   | TensorFlow |
|--------------------|-----------|------------|
| Training time (s)  | 16.98     | 21.95      |
| Inference time (s) | 0.87      | 2.89       |
| Memory (GB)        | 3.5       | 1.7        |
| mAP score          | 74.2      | 73.8       |

**Key finding:** PyTorch consistently outperforms TensorFlow in inference speed across both models, while TensorFlow has a lower overall memory footprint in production deployments.

---

## Tech Stack

- **PyTorch** + **TorchVision** — model loading and inference
- **TensorFlow / Keras** — TF model implementation
- **Flask** + **Flask-CORS** — REST API for benchmark data
- **Pillow / OpenCV** — image preprocessing
- **NumPy** — numerical operations

---

## Project Structure

```
.
├── api/
│   └── app.py                  # Flask REST API serving benchmark results
├── pytorch_model/
│   └── inference.py            # Faster R-CNN inference (PyTorch)
├── tensorflow_notes/
│   └── README.md               # SSD MobileNet V2 benchmark notes
├── sample_data/
│   └── test_image.jpg          # Sample test image
├── results/
│   └── benchmark_results.json  # Benchmark output
├── setup/
│   ├── setup_windows.bat
│   └── setup_mac.sh
├── report.pdf                  # Project report
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/strawberrykyuu/real-time-object-detection-pytorch-vs-tensorflow.git
cd real-time-object-detection-pytorch-vs-tensorflow
```

### 2. Create and activate a virtual environment

**Windows:**
```bat
python -m venv venv
venv\Scripts\activate
```

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Or use the provided setup scripts:
```bash
# Windows
setup\setup_windows.bat

# Mac / Linux
chmod +x setup/setup_mac.sh && ./setup/setup_mac.sh
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

### Run PyTorch inference demo

```bash
python pytorch_model/inference.py
```

Loads Faster R-CNN (COCO pretrained), runs inference on `sample_data/test_image.jpg`, and saves results to `results/`.

### Start the benchmark API

```bash
python api/app.py
```

API runs at `http://localhost:5000`.

| Endpoint            | Method | Description                    |
|---------------------|--------|--------------------------------|
| `/`                 | GET    | API status and available routes |
| `/api/performance`  | GET    | Framework-level metrics         |
| `/api/models`       | GET    | Per-model benchmark results     |
| `/api/benchmark`    | POST   | Simulate a benchmark run        |

**Example:**
```bash
curl http://localhost:5000/api/models
curl -X POST http://localhost:5000/api/benchmark \
     -H "Content-Type: application/json" \
     -d '{"framework": "pytorch"}'
```

---

## Requirements

- Python 3.8+
- 4 GB RAM minimum (8 GB recommended for Faster R-CNN)
- Internet connection on first run (model weights downloaded automatically via TorchVision)

---

## Authors

- **Gaurika Nawani** — [@strawberrykyuu](https://github.com/strawberrykyuu)
- **Praveet Gupta**
- **Godwin Thomas**
- **Sarthak Vyavhare**

---

## License

This project is intended for academic and research purposes.
