@echo off
setlocal
pushd "%~dp0.." || exit /b 1
if exist "%USERPROFILE%\.madeira-usb\Scripts\python.exe" (
  "%USERPROFILE%\.madeira-usb\Scripts\python.exe" -B madeira.py
) else (
  py -3 -B madeira.py
)
popd
pause
