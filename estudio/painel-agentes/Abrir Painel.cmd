@echo off
title Painel de Agentes
cd /d "%~dp0"
node server.js
echo.
echo (Feche esta janela para parar o painel.)
pause >nul
