# 退休年龄计算MCP服务启动脚本
Write-Host "退休年龄计算MCP服务启动脚本" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

function Show-Menu {
    Write-Host ""
    Write-Host "请选择要启动的服务:" -ForegroundColor Yellow
    Write-Host "1. 测试退休计算器" -ForegroundColor Cyan
    Write-Host "2. 启动MCP服务器" -ForegroundColor Cyan
    Write-Host "3. 启动Web界面" -ForegroundColor Cyan
    Write-Host "4. 退出" -ForegroundColor Cyan
}

function Start-Test {
    Write-Host ""
    Write-Host "启动测试服务..." -ForegroundColor Green
    python test_retirement.py
    Read-Host "按回车键继续"
}

function Start-MCPServer {
    Write-Host ""
    Write-Host "启动MCP服务器..." -ForegroundColor Green
    Write-Host "按 Ctrl+C 停止服务器" -ForegroundColor Yellow
    try {
        python mcp_server.py
    }
    catch {
        Write-Host "MCP服务器已停止" -ForegroundColor Red
    }
    Read-Host "按回车键继续"
}

function Start-WebInterface {
    Write-Host ""
    Write-Host "启动Web界面..." -ForegroundColor Green
    Write-Host "访问地址: http://localhost:5000" -ForegroundColor Yellow
    Write-Host "按 Ctrl+C 停止服务器" -ForegroundColor Yellow
    try {
        python web_interface.py
    }
    catch {
        Write-Host "Web服务已停止" -ForegroundColor Red
    }
    Read-Host "按回车键继续"
}

# 主循环
do {
    Show-Menu
    $choice = Read-Host "请输入选择 (1-4)"
    
    switch ($choice) {
        "1" { Start-Test }
        "2" { Start-MCPServer }
        "3" { Start-WebInterface }
        "4" { 
            Write-Host ""
            Write-Host "感谢使用退休年龄计算MCP服务！" -ForegroundColor Green
            break 
        }
        default { 
            Write-Host "无效选择，请重新输入" -ForegroundColor Red 
        }
    }
} while ($choice -ne "4")

Read-Host "按回车键退出"
