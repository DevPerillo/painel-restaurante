@echo off
title Restaurante PulseDark - Gestao de Clientes
chcp 65001 > nul

echo ========================================================
echo   Restaurante PulseDark - Sistema de Clientes e Pedidos
echo ========================================================
echo.

:: Verifica se a porta 8000 ja esta ativa
netstat -ano | findstr :8000 | findstr LISTENING > nul
if %errorlevel% neq 0 (
    echo [1/2] Iniciando servidor local (server.py)...
    start "Servidor PulseDark (Porta 8000)" python server.py
    timeout /t 2 /nobreak > nul
) else (
    echo [1/2] Servidor local ja esta em execucao na porta 8000.
)

echo [2/2] Abrindo navegador em http://localhost:8000 ...
start http://localhost:8000

echo.
echo Tudo pronto! O sistema esta aberto no seu navegador.
echo Todas as alteracoes salvam em tempo real no arquivo clientes.json!
echo.
timeout /t 3 /nobreak > nul
exit
