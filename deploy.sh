#!/bin/bash
# 部署脚本

echo "===== 部署FA业务系统前端到Vercel ====="

# 进入前端目录
cd frontend

# 安装依赖
echo "安装依赖..."
npm install

# 构建项目
echo "构建项目..."
npm run build

# 部署到Vercel (使用默认设置)
echo "部署到Vercel..."
vercel --prod --yes

echo "===== 部署完成 ====="
