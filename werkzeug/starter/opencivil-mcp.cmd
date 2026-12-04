@echo off
rem Der Zugang fuer MCP von OpenCivilToolkitSIA: Claude und andere Programme
rem rechnen damit, ueber stdin und stdout.
"%~dp0python\python.exe" -I -X utf8 "%~dp0start.py" opencivil.mcp %*
