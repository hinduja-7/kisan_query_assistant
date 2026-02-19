# Run script for Kisan Call Centre Streamlit app

# Check if virtual environment exists
if (!(Test-Path ".venv")) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

# Activate virtual environment
Write-Host "Activating virtual environment..."
& .\.venv\Scripts\Activate.ps1

# Install requirements if not already installed
Write-Host "Installing requirements..."
pip install -r requirements.txt

# Run the Streamlit app
Write-Host "Starting Streamlit app..."
streamlit run ui/app.py