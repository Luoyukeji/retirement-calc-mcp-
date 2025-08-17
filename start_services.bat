@echo off
echo 退休年龄计算MCP服务启动脚本
echo ========================================

echo.
echo 请选择要启动的服务:
echo 1. 测试退休计算器
echo 2. 启动MCP服务器
echo 3. 启动Web界面
echo 4. 退出

:menu
set /p choice=请输入选择 (1-4): 

if "%choice%"=="1" goto test
if "%choice%"=="2" goto mcp
if "%choice%"=="3" goto web
if "%choice%"=="4" goto exit
echo 无效选择，请重新输入
goto menu

:test
echo.
echo 启动测试服务...
python test_retirement.py
pause
goto menu

:mcp
echo.
echo 启动MCP服务器...
echo 按 Ctrl+C 停止服务器
python mcp_server.py
pause
goto menu

:web
echo.
echo 启动Web界面...
echo 访问地址: http://localhost:5000
echo 按 Ctrl+C 停止服务器
python web_interface.py
pause
goto menu

:exit
echo.
echo 感谢使用退休年龄计算MCP服务！
pause
