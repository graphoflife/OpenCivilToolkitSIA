@echo off
rem OpenCivilToolkitSIA: oeffnet das Programm in einem eigenen Fenster. Laeuft es
rem schon, oeffnet es nur ein neues Fenster; es endet, wenn keines mehr offen ist.
rem Dieses Fenster zeigt, was es meldet; aus dem Startmenue startet es ohne.
rem Mit dem Python dieses Ordners, ohne PYTHONPATH und ohne Pakete des Benutzers.
"%~dp0python\python.exe" -I -X utf8 "%~dp0start.py" opencivil.programm %*
if errorlevel 1 pause
