@echo off
cd /d "%~dp0"
echo ========================================
echo   Google Places Scraper Launcher
echo ========================================
echo.

REM === CUSTOMIZE YOUR SEARCH SETTINGS BELOW ===
set "QUERY=coffee shops in Blantyre"
set "MAX_RESULTS=50"
set "OUTPUT=places.csv"
set "LOCATION="
set "RADIUS="
REM ============================================

echo Starting scraper...
echo Query: %QUERY%
echo Output: %OUTPUT%
echo.

set "CMD=python scraper.py --query "%QUERY%" --max-results %MAX_RESULTS% --output "%OUTPUT%""
if defined LOCATION set "CMD=%CMD% --location %LOCATION%"
if defined RADIUS set "CMD=%CMD% --radius %RADIUS%"

echo Running: %CMD%
echo.
%CMD%

echo.
if %errorlevel% equ 0 (
    echo [SUCCESS] Results saved to %OUTPUT%
) else (
    echo [ERROR] Scraper failed. Check the messages above.
)
pause