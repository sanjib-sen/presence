@echo off
title Cognitum Seed - Install Trust Certificate
echo.
echo   Cognitum Seed - Trust Certificate Installer
echo   ============================================
echo.
echo   This installs the Cognitum CA certificate so your browser
echo   trusts your Cognitum Seed device without security warnings.
echo.
echo   This is a one-time setup. After installing, all Cognitum
echo   devices will be trusted automatically.
echo.
echo   The certificate is name-constrained and can ONLY sign
echo   certificates for Cognitum devices (169.254.x.x and .local).
echo.
pause

:: Install to Windows cert store (Trusted Root)
certutil -addstore Root "%~dp0cognitum-ca.crt"

if %errorlevel% equ 0 (
    echo.
    echo   [OK] Cognitum CA certificate installed successfully.
    echo.
    echo   You can now access your Cognitum Seed at:
    echo     https://169.254.42.1:8443
    echo     https://cognitum.local:8443
    echo.
    echo   No more browser warnings!
) else (
    echo.
    echo   [ERROR] Installation failed.
    echo   Try right-clicking this file and selecting "Run as administrator".
)
echo.
pause
