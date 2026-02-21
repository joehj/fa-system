# FA业务系统 - 部署脚本
# 请在PowerShell中运行此脚本

Write-Host "===== 开始部署FA业务系统 =====" -ForegroundColor Green

# 进入项目目录
Set-Location "c:\Users\Joehj\Documents\BaiduSyncdisk\2026\Trae\workspace\FAI"

# 配置GitHub仓库
Write-Host "配置GitHub仓库..." -ForegroundColor Yellow
git remote set-url origin https://github.com/joehj/fa-system.git

# 推送到GitHub
Write-Host "推送到GitHub..." -ForegroundColor Yellow
# 注意：首次推送可能需要输入GitHub用户名和Personal Access Token
git push -u origin main

Write-Host "===== 推送完成 =====" -ForegroundColor Green
Write-Host "现在可以到Vercel部署了！" -ForegroundColor Cyan

pause
