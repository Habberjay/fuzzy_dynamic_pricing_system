# PowerShell helper to build a single-file Windows executable using PyInstaller
# Run this from the project folder: .\build_exe.ps1

$ErrorActionPreference = 'Stop'

Write-Host "Updating pip and installing build dependencies..."
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

Write-Host "Running PyInstaller to build one-file executable..."
python -m PyInstaller --onefile --name fuzzy_dynamic_pricing_system fuzzy_dynamic_pricing_system.py

Write-Host "Build finished. The executable will be in the 'dist' folder."