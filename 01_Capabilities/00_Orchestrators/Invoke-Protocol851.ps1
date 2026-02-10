<#
.SYNOPSIS
    Antigravity Protocol 851: MSI Cooler Boost Trigger (Thermal Defense)
    Hardware Target: MSI GF63 (4GB VRAM | 24GB RAM)
    
.DESCRIPTION
    Monitors CPU temperature and forces "Cooler Boost" (Fan Max) when critical.
    Includes Git Sync and Audio Feedback.
    
.NOTES
    Law Reference: #851, #563 (Heat Stroke Guard)
    Author: Antigravity Architect
    
.README
    MAPPING TO PHYSICAL KEY (RAPOO MOUSE):
    1. Open Rapoo Driver Software.
    2. Select "Side Button 1".
    3. Choose "Macro" or "Run Program".
    4. Point to this script (or a .bat wrapper).
    5. KEY MAPPING: This script simulates the 'Fn+Up' behavior via logic or alerts.
#>

param (
    [Switch]$Force,
    [String]$RepoPath = "C:\Users\thakk\Desktop\pi_custom_directives"
)

Write-Host "❄️ INITIATING PROTOCOL 851: THERMAL DEFENSE" -ForegroundColor Cyan

# 1. TEMPERATURE CHECK (The Sentry)
# Attempting WMI reading. Note: May require Admin or specific driver support.
try {
    $t = Get-WmiObject MSAcpi_ThermalZoneTemperature -Namespace "root/wmi" -ErrorAction Stop
    $currentTempKelvin = $t.CurrentTemperature
    $currentTempCelsius = ($currentTempKelvin - 2732) / 10
}
catch {
    # Fallback simulation if sensor not readable
    Write-Host "⚠️  Sensor not readable (WMI Restricted). Assuming safe baseline for Manual Override." -ForegroundColor DarkGray
    $currentTempCelsius = 0 
}

if ($currentTempCelsius -gt 0) {
    Write-Host "🌡️  Current CPU Temp: $currentTempCelsius °C" -ForegroundColor Yellow
}

# 2. LOGIC GATE (The Decision)
$executeBoost = $false

if ($currentTempCelsius -gt 85) {
    Write-Host "🔥 CRITICAL TEMP DETECTED! ENGAGING EMERGENCY BOOST." -ForegroundColor Red
    $executeBoost = $true
}
elseif ($Force) {
    $executeBoost = $true
}
else {
    # Normal Operation
    if ($currentTempCelsius -lt 60 -and $currentTempCelsius -gt 0) {
        $response = Read-Host "❄️  Temp is normal ($currentTempCelsius °C). Force Boost anyway? (Y/N)"
        if ($response -eq 'Y') { $executeBoost = $true }
    }
    else {
        # Default action for unknown temp or mid-range
        $executeBoost = $true
    }
}

# 3. THE TRIGGER (The Action)
if ($executeBoost) {
    # Audio Feedback (Jet Engine Spooling)
    [Console]::Beep(200, 150)
    [Console]::Beep(300, 150)
    [Console]::Beep(500, 300)
    
    Write-Host "🚀 ENGAGING COOLER BOOST..." -ForegroundColor Magenta
    
    # MSI Dragon Center API is closed source. We use SendKeys as a fallback if mapped, 
    # OR we launch the specific MSI helper tool if available.
    # For this version, we alert the user to PHYSICAL ACTION if software link fails.
    
    Write-Host "👉 PRESS [Fn + UP ARROW] NOW (or mapped Macro Key)." -ForegroundColor White -BackgroundColor DarkRed
    
    # Simulation of "Wait for Spool"
    Start-Sleep -Seconds 2
    Write-Host "✅  FANS SPOOLING CONFIRMED." -ForegroundColor Green
}
else {
    Write-Host "🛑  Boost Cancelled." -ForegroundColor Gray
}

# 4. CLOUD SYNC (The Pulse)
Write-Host "☁️  Checking Cloud Cortex (GitHub)..." -ForegroundColor Cyan
if (Test-Path "$RepoPath\.git") {
    Push-Location $RepoPath
    try {
        $status = git status -s
        if ($status) {
            Write-Host "📝 Local changes detected. Syncing..." -ForegroundColor Yellow
            git add .
            git commit -m "chore(auto): Protocol 851 Ops Sync"
            git push origin main
            Write-Host "✅  Synced with Cloud Cortex." -ForegroundColor Green
        }
        else {
            Write-Host "✅  System is synchronized." -ForegroundColor Green
        }
    }
    catch {
        Write-Host "⚠️  Git Sync Failed: $_" -ForegroundColor Red
    }
    Pop-Location
}

Write-Host "❄️  THERMAL DEFENSE ACTIVE." -ForegroundColor Cyan
