"""
Flask REST API — Deep Learning Framework Comparison
Serves pre-computed benchmark results for PyTorch vs TensorFlow.

Run: python api/app.py
Endpoints:
  GET  /api/performance   — overall framework metrics
  GET  /api/models        — per-model benchmark results
  POST /api/benchmark     — simulate a benchmark run
"""
import platform
import random
from datetime import datetime
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

CURRENT_OS = platform.system()

BENCHMARK_DATA = {
    "frameworks": {
        "pytorch":     {"training_time_s": 16.98, "inference_time_s": 0.87, "memory_gb": 3.5, "map_score": 74.2},
        "tensorflow":  {"training_time_s": 21.95, "inference_time_s": 2.89, "memory_gb": 1.7, "map_score": 73.8},
    },
    "models": {
        "faster_rcnn": {
            "pytorch":    {"map": 37.0, "inference_ms": 841.0,  "fps": 1.2,  "memory_gb": 2.1},
            "tensorflow": {"map": 37.0, "inference_ms": 4151.0, "fps": 0.24, "memory_gb": 2.8},
        },
        "ssd_mobilenet": {
            "pytorch":    {"map": 19.3, "inference_ms": 167.9, "fps": 6.0, "memory_gb": 0.8},
            "tensorflow": {"map": 18.2, "inference_ms": 290.4, "fps": 3.4, "memory_gb": 1.2},
        },
    },
}


@app.route("/")
def index():
    return jsonify({
        "service": "Deep Learning Framework Comparison API",
        "platform": CURRENT_OS,
        "status": "running",
        "endpoints": ["/api/performance", "/api/models", "/api/benchmark"],
    })


@app.route("/api/performance")
def get_performance():
    return jsonify({"status": "success", "data": BENCHMARK_DATA["frameworks"], "platform": CURRENT_OS})


@app.route("/api/models")
def get_models():
    return jsonify({"status": "success", "data": BENCHMARK_DATA["models"], "platform": CURRENT_OS})


@app.route("/api/benchmark", methods=["POST"])
def run_benchmark():
    config = request.get_json(silent=True) or {}
    framework = config.get("framework", "pytorch")

    result = {
        "framework": framework,
        "inference_time_s": round(random.uniform(0.5, 2.0), 3),
        "memory_gb": round(random.uniform(1.0, 3.0), 2),
        "platform": CURRENT_OS,
        "timestamp": datetime.now().isoformat(),
    }
    return jsonify({"status": "success", "results": result})


if __name__ == "__main__":
    print("Starting Deep Learning Framework Comparison API...")
    print(f"Platform: {CURRENT_OS}")
    print("API: http://localhost:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)
