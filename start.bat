@echo off
setlocal enabledelayedexpansion
:: Add the following line to prevent the app from crashing in event of error
if not defined in_subprocess (cmd /k set in_subprocess=y ^& %0 %*) & exit )  

call cls

echo ======================================================================
echo    OpenAI Email Assistant - Started at %date% %time%
echo ======================================================================


call .venv\Scripts\activate
python main.py %*

endlocal
exit /b !ERRORLEVEL!
