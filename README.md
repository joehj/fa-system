# FA业务系统

AI驱动的FA工作平台 - 智能项目与投资人匹配系统

## 项目结构

```
fa-system/
├── backend/           # FastAPI后端
│   ├── app/
│   │   ├── api/      # API路由
│   │   ├── core/     # 核心配置
│   │   ├── models/   # 数据模型
│   │   └── schemas/  # Pydantic模型
│   ├── main.py       # 应用入口
│   └── requirements.txt
│
├── frontend/         # Next.js前端
│   ├── src/
│   │   ├── api/      # API客户端
│   │   ├── components/# 公共组件
│   │   ├── pages/    # 页面
│   │   └── store/    # 状态管理
│   └── package.json
│
└── .trae/
    └── documents/    # 设计文档
```

## 技术栈

### 后端
- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite/PostgreSQL

### 前端
- Next.js 14
- React 18
- TypeScript
- Ant Design 5
- Zustand

## 快速开始

### 后端

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

访问 http://localhost:8000/docs 查看API文档

### 前端

```bash
cd frontend
npm install
npm run dev
```

访问 http://localhost:3000

## 功能

- 用户注册/登录
- 项目管理（CRUD）
- 投资人管理（CRUD）
- AI智能匹配
- 收藏功能

## 部署

### Vercel

1. 将代码推送到GitHub
2. 在Vercel中导入项目
3. 配置环境变量
4. 部署

## License

MIT
