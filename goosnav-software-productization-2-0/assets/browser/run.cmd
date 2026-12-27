@echo off
setlocal DisableDelayedExpansion
if not exist "%~dp0Open.html" goto missing
start "" "%~dp0Open.html"
exit /b %errorlevel%
:missing
echo Extract the full download and open Open.html in your browser. 1>&2
exit /b 1
