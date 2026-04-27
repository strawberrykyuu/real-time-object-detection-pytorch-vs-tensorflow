# TensorFlow Model — SSD MobileNet V2

This module contains the TensorFlow/Keras implementation of SSD MobileNet V2 for object detection.

## Benchmark Results

| Metric            | Value  |
|-------------------|--------|
| mAP (COCO)        | 18.2   |
| Inference time    | 290 ms |
| FPS               | 3.4    |
| Memory usage      | 1.2 GB |

## Dependencies

```
tensorflow>=2.10
opencv-python
numpy
```

## Usage

```python
# To be run from project root
python tensorflow_model/inference.py --image sample_data/test_image.jpg
```
