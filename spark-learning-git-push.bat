@echo off
setlocal
title Spark Learning Git Push

echo Running Git commands...
git add .
if errorlevel 1 goto failed

git commit -m "spark-learning"
if errorlevel 1 goto failed

git push -u origin main
if errorlevel 1 goto failed

echo.
echo All Git commands completed successfully.
pause
exit /b 0

:failed
echo.
echo A Git command failed. Check the error above.
pause
exit /b 1
