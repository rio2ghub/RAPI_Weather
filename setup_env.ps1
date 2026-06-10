<#
PowerShell helper to create/activate a virtual environment and install requirements.
Run from the project root with PowerShell:

    .\setup_env.ps1

#>

$venvDir = ".venv"

if (-not (Test-Path $venvDir)) {
    Write-Host "Creating virtual environment in $venvDir..."
    python -m venv $venvDir
} else {
    Write-Host "Virtual environment already exists." -ForegroundColor Yellow
}

Write-Host "Activating virtual environment..."
.\$venvDir\Scripts\Activate.ps1

Write-Host "Installing dependencies..."
pip install -r requirements.txt

Write-Host "Setup complete. Use 'deactivate' to exit the environment."