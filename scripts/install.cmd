@echo off
REM ============================================================================
REM Daedalus Agent Installer for Windows (CMD wrapper)
REM ============================================================================
REM This batch file launches the PowerShell installer for users running CMD.
REM
REM Usage:
REM   curl -fsSL https://raw.githubusercontent.com/Shahzar07/daedalus-agent/main/scripts/install.cmd -o install.cmd && install.cmd && del install.cmd
REM
REM Or if you're already in PowerShell, use the direct command instead:
REM   iex (irm https://shahzar07.github.io/daedalus-agent/install.ps1)
REM ============================================================================

echo.
echo  Daedalus Agent Installer
echo  Launching PowerShell installer...
echo.

powershell -ExecutionPolicy ByPass -NoProfile -Command "iex (irm https://shahzar07.github.io/daedalus-agent/install.ps1)"

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo  Installation failed. Please try running PowerShell directly:
    echo    powershell -ExecutionPolicy ByPass -c "iex (irm https://shahzar07.github.io/daedalus-agent/install.ps1)"
    echo.
    pause
    exit /b 1
)
