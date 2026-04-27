#!/bin/bash
echo "🚀 Setting up Deep Learning Framework Comparison Project (Mac/Unix)..."

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    echo "Visit: https://www.python.org/downloads/"
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv dl_comparison_env

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source dl_comparison_env/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📋 Installing Python packages..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating project directories..."
mkdir -p data/coco
mkdir -p models/pytorch
mkdir -p models/tensorflow
mkdir -p results
mkdir -p static/images
mkdir -p templates
mkdir -p sample_images

echo "✅ Setup complete!"
echo ""
echo "🎯 To start the project:"
echo "   1. Run: source dl_comparison_env/bin/activate"
echo "   2. Start API: python3 flask_api.py"
echo "   3. Run demo: python3 demo.py"
echo ""
echo "🌐 Web app: Open the provided web application link"
