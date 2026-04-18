# Simulation du test GitLab en PowerShell
pip install -r requirements.txt
python monitor.py
if (Test-Path incident.yaml) { 
    Write-Host "PIPELINE SUCCESS: Rapport généré" -ForegroundColor Green 
} else { 
    Write-Host "PIPELINE FAILED" -ForegroundColor Red
    exit 1 
}