@echo off
echo Installing dependencies...
pip install -q groq python-dotenv

echo.
echo Running E-commerce Product Copy Generator...
echo --------------------------------------------
python main.py

echo.
pause
