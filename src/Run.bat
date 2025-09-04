@ECHO OFF
title FantasyLeaguePrediction

SET /p Team1="Enter Team 1 Name: "
SET /p Team2="Enter Team 2 Name: "

ECHO.
ECHO Generating Best Combination of Playing XI in Fantasy League for '%Team1%' ^& '%Team2%'
ECHO.

python main.py --teams %Team1% %Team2%

pause
