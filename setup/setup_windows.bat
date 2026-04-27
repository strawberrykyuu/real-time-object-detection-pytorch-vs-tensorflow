@echo off
echo 🚀 Setting up Deep Learning Framework Comparison Project (Windows)...

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv dl_comparison_env

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call dl_comparison_env\Scripts\activate.bat

REM Upgrade pip
echo ⬆️ Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo 📋 Installing Python packages...
pip install -r requirements.txt

REM Create necessary directories
echo 📁 Creating project directories...
if not exist "data\coco" mkdir data\coco
if not exist "models\pytorch" mkdir models\pytorch
if not exist "models\tensorflow" mkdir models\tensorflow
if not exist "results" mkdir results
if not exist "static\images" mkdir static\images
if not exist "templates" mkdir templates
if not exist "sample_images" mkdir sample_images

echo ✅ Setup complete!
echo.
echo 🎯 To start the project:
echo    1. Run: dl_comparison_env\Scripts\activate.bat
echo    2. Start API: python flask_api.py
echo    3. Run demo: python demo.py
echo.
echo 🌐 Web app: Open the provided web application link
pause
