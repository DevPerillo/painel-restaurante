@echo off
title Servidor Restaurante PulseDark
chcp 65001 > nul
echo ========================================================
echo   Iniciando Servidor Local - PulseDark Restaurante
echo ========================================================
echo   Acesse no seu navegador: http://localhost:8000
echo   Todas as alteracoes serao salvas em clientes.json!
echo ========================================================
python server.py
pause
