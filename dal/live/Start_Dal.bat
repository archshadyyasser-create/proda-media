@echo off
rem Opens Dal live face full screen and starts the camera by itself. Close with Alt+F4.
rem Keep this file in the same folder as PRODA_Dal_Live.html
setlocal
set "APP=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not exist "%APP%" set "APP=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
if not exist "%APP%" set "APP=%LocalAppData%\Google\Chrome\Application\chrome.exe"
if not exist "%APP%" set "APP=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not exist "%APP%" (echo Chrome or Edge was not found. & pause & exit /b 1)
set "DIR=%~dp0"
set "DIR=%DIR:\=/%"
rem A separate browser profile, so the camera permission given here never touches your normal browser
start "" "%APP%" --kiosk --no-first-run --use-fake-ui-for-media-stream --user-data-dir="%LocalAppData%\PRODA_Dal_Live" "file:///%DIR%PRODA_Dal_Live.html?auto=1"
