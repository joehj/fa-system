# FA业务系统 - 技术架构设计文档

## 文档信息
- **版本**：V1.0
- **日期**：2026年2月21日
- **状态**：技术方案初稿

---

## 第一部分：系统架构设计

### 1.1 整体架构图

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              客户端层                                     │
│  ┌───────────────┐  ┌───────────────┐  ┌───────────────┐              │
│  │   Web应用      │  │   移动端H5     │  │   小程序      │              │
│  │  React+TS     │  │  React         │  │   Taro        │              │
│  │  Ant Design   │  │  Vant          │  │  Vue3         │              │
│  └───────┬───────┘  └───────┬───────┘  └───────┬───────┘              │
└──────────│──────────────────│──────────────────│────────────────────────┘
           │                  │                  │
           ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                              网关层                                      │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                         Nginx                                      │  │
│  │  • 负载均衡        • SSL/TLS终端      • 静态资源服务              │  │
│  │  • 请求限流        • Gzip压缩         • 缓存策略                   │  │
│  └───────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                              应用层                                      │
│  ┌────────────────────┐    ┌────────────────────┐                      │
│  │    前端服务         │    │    后端服务         │                      │
│  │    Next.js         │    │    FastAPI         │                      │
│  │    Node.js 18+     │    │    Python 3.11+   │                      │
│  │    端口: 3000      │    │    端口: 8000      │                      │
│  └────────────────────┘    └────────────────────┘                      │
│                                                                         │
│  ┌────────────────────┐    ┌────────────────────┐                      │
│  │    AI推理服务       │    │    定时任务服务     │                      │
│  │    Python          │    │    Celery          │                      │
│  │    Torch           │    │    Redis          │                      │
│  │    端口: 8001      │    │    Flower         │                      │
│  └────────────────────┘    └────────────────────┘                      │
└─────────────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                              数据层                                      │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐        │
│  │ PostgreSQL │  │   Redis    │  │  Milvus   │  │   MinIO    │        │
│  │  主数据库   │  │  缓存/队列 │  │ 向量数据库 │  │  对象存储  │        │
│  │  5432      │  │  6379      │  │  19530    │  │  9000      │        │
│  └────────────┘  └────────────┘  └────────────┘  └────────────┘        │
└─────────────────────────────────────────────────────────────────────────┘
```

### 1.2 系统分层架构

```
┌────────────────────────────────────────────────────┐
│                   表现层 (Presentation)              │
│  React + TypeScript + Ant Design                  │
│  • 页面组件    • 状态管理    • 路由管理           │
└────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────┐
│                   API网关层 (API Gateway)           │
│  FastAPI + Uvicorn                                │
│  • 路由分发    • 请求校验    • 响应格式化          │
└────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────┐
│                   业务逻辑层 (Business Logic)       │
│  FastAPI + Pydantic                               │
│  • 项目服务    • 投资人服务  • 匹配服务           │
│  • 用户服务    • 文件服务    • 通知服务           │
└────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────┐
│                   数据访问层 (Data Access)         │
│  SQLAlchemy + Redis + Milvus                      │
│  • ORM映射    • 缓存管理    • 向量检索           │
└────────────────────────────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────┐
│                   基础设施层 (Infrastructure)      │
│  PostgreSQL + Redis + MinIO + Docker             │
│  • 数据存储    • 消息队列    • 文件存储          │
└────────────────────────────────────────────────────┘
```

### 1.3 服务模块划分

| 服务模块 | 技术栈 | 职责 | 端口 |
|----------|--------|------|------|
| frontend | Next.js | 前端应用 | 3000 |
| backend | FastAPI | 后端API | 8000 |
| ai-engine | Python | AI推理服务 | 8001 |
| celery-worker | Celery | 异步任务 | - |
| nginx | Nginx | 反向代理/负载均衡 | 80/443 |

---

## 第二部分：技术栈选型

### 2.1 前端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| React | 18.x | UI框架 |
| TypeScript | 5.x | 类型安全 |
| Next.js | 14.x | SSR框架 |
| Ant Design | 5.x | UI组件库 |
| Zustand | 4.x | 状态管理 |
| React Query | 5.x | 服务端状态管理 |
| Axios | 1.x | HTTP客户端 |
| React Router | 6.x | 路由管理 |
| dayjs | 1.x | 日期处理 |
| ahooks | 3.x | React Hooks库 |

### 2.2 后端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.11 | 运行时 |
| FastAPI | 0.109.x | Web框架 |
| SQLAlchemy | 2.x | ORM |
| Pydantic | 2.x | 数据验证 |
| PostgreSQL | 16.x | 主数据库 |
| Redis | 7.x | 缓存/消息队列 |
| Alembic | 1.13.x | 数据库迁移 |
| PyJWT | 2.x | JWT认证 |
| Python-multipart | 0.0.x | 文件上传 |
| httpx | 0.26.x | HTTP客户端 |

### 2.3 AI引擎技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| PyTorch | 2.1.x | 深度学习框架 |
| Scikit-learn | 1.4.x | 机器学习 |
| Milvus | 2.3.x | 向量数据库 |
| NumPy | 1.26.x | 数值计算 |
| Pandas | 2.1.x | 数据处理 |

### 2.4 基础设施

| 技术 | 版本 | 用途 |
|------|------|------|
| Docker | 24.x | 容器化 |
| Docker Compose | 2.x | 容器编排 |
| Nginx | 1.25.x | Web服务器 |
| MinIO | 2024.x | 对象存储 |
| Prometheus | 2.x | 监控 |
| Grafana | 10.x | 可视化 |

---

## 第三部分：数据库设计

### 3.1 数据库集群规划

```
┌─────────────────────────────────────────────────────────┐
│                    PostgreSQL 主库                       │
│  • 端口: 5432                                          │
│  • 用户: fa_user                                       │
│  • 数据库: fa_db                                        │
│  • 配置: 主从复制 (1主2从)                              │
└─────────────────────────────────────────────────────────┘
```

### 3.2 核心表结构设计

#### 3.2.1 用户表 (users)

```python
class User(Base):
    __tablename__ = "users"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(20), unique=True, index=True)
    avatar = Column(String(500))
    role = Column(Enum(UserRole), default=UserRole.USER)
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE)
    last_login_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

#### 3.2.2 项目表 (projects)

```python
class Project(Base):
    __tablename__ = "projects"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False, index=True)
    project_no = Column(String(50), unique=True, nullable=False, index=True)
    short_name = Column(String(50), nullable=False)
    company_name = Column(String(200), nullable=False)
    region_id = Column(BigInteger, ForeignKey("dict_regions.id"))
    industry_id = Column(BigInteger, ForeignKey("dict_industries.id"))
    stage_id = Column(BigInteger, ForeignKey("dict_stages.id"))
    amount_min = Column(Numeric(15, 2))
    amount_max = Column(Numeric(15, 2))
    valuation = Column(Numeric(15, 2))
    previous_amount = Column(Numeric(15, 2))
    previous_valuation = Column(Numeric(15, 2))
    invested_companies = Column(String(500))
    return_investment = Column(Text)
    historical_finance = Column(Text)
    connection_status = Column(String(50))
    has_fa_agreement = Column(Boolean, default=False)
    status = Column(Enum(ProjectStatus), default=ProjectStatus.POTENTIAL)
    remark = Column(Text)
    is_favorited = Column(Boolean, default=False)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

#### 3.2.3 投资人表 (investors)

```python
class Investor(Base):
    __tablename__ = "investors"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False, index=True)
    name = Column(String(200), nullable=False)
    short_name = Column(String(100))
    type = Column(Enum(InvestorType))
    logo = Column(String(500))
    founded_year = Column(Integer)
    scale = Column(String(100))
    address = Column(String(300))
    description = Column(Text)
    is_favorited = Column(Boolean, default=False)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

#### 3.2.4 投资人偏好表 (investor_preferences)

```python
class InvestorPreference(Base):
    __tablename__ = "investor_preferences"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    investor_id = Column(BigInteger, ForeignKey("investors.id"), nullable=False)
    industry_ids = Column(JSON)  # [1, 2, 3]
    region_ids = Column(JSON)     # [1, 2, 3]
    stage_ids = Column(JSON)      # [1, 2, 3]
    amount_min = Column(Numeric(15, 2))
    amount_max = Column(Numeric(15, 2))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

#### 3.2.5 联系人表 (contacts)

```python
class Contact(Base):
    __tablename__ = "contacts"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    investor_id = Column(BigInteger, ForeignKey("investors.id"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    position = Column(String(100))
    phone = Column(String(20))
    email = Column(String(100))
    wechat = Column(String(100))
    relation_level = Column(Integer, default=3)  # 1-5星
    is_primary = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

#### 3.2.6 匹配记录表 (match_records)

```python
class MatchRecord(Base):
    __tablename__ = "match_records"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    project_id = Column(BigInteger, ForeignKey("projects.id"), nullable=False, index=True)
    investor_id = Column(BigInteger, ForeignKey("investors.id"), nullable=False, index=True)
    match_type = Column(Enum(MatchType))  # PROJECT_TO_INVESTOR, INVESTOR_TO_PROJECT
    match_score = Column(Integer, nullable=False)
    match_level = Column(Enum(MatchLevel))  # HIGH, MEDIUM, LOW
    industry_pts = Column(Integer, default=0)
    stage_pts = Column(Integer, default=0)
    amount_pts = Column(Integer, default=0)
    history_pts = Column(Integer, default=0)
    reason = Column(Text)
    is_viewed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        UniqueConstraint('project_id', 'investor_id', name='uk_project_investor'),
    )
```

#### 3.2.7 项目文档表 (project_documents)

```python
class ProjectDocument(Base):
    __tablename__ = "project_documents"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    project_id = Column(BigInteger, ForeignKey("projects.id"), nullable=False, index=True)
    file_name = Column(String(255), nullable=False)
    file_url = Column(String(500), nullable=False)
    file_type = Column(String(50))
    file_size = Column(BigInteger)
    uploaded_by = Column(BigInteger, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
```

#### 3.2.8 字典表

```python
class DictIndustry(Base):
    __tablename__ = "dict_industries"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    parent_id = Column(BigInteger, default=0)
    level = Column(Integer, default=1)
    sort_order = Column(Integer, default=0)

class DictRegion(Base):
    __tablename__ = "dict_regions"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    parent_id = Column(BigInteger, default=0)
    level = Column(Integer, default=1)
    sort_order = Column(Integer, default=0)

class DictStage(Base):
    __tablename__ = "dict_stages"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    sort_order = Column(Integer, default=0)
```

### 3.3 索引设计

```sql
-- 用户表索引
CREATE INDEX idx_users_phone ON users(phone);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_status ON users(status);

-- 项目表索引
CREATE INDEX idx_projects_user_id ON projects(user_id);
CREATE INDEX idx_projects_status ON projects(status);
CREATE INDEX idx_projects_industry ON projects(industry_id);
CREATE INDEX idx_projects_region ON projects(region_id);
CREATE INDEX idx_projects_stage ON projects(stage_id);
CREATE INDEX idx_projects_created ON projects(created_at DESC);

-- 投资人表索引
CREATE INDEX idx_investors_user_id ON investors(user_id);
CREATE INDEX idx_investors_type ON investors(type);
CREATE INDEX idx_investors_name ON investors(name);

-- 匹配记录表索引
CREATE INDEX idx_match_project_score ON match_records(project_id, match_score DESC);
CREATE INDEX idx_match_investor_score ON match_records(investor_id, match_score DESC);
CREATE INDEX idx_match_created ON match_records(created_at DESC);
```

---

## 第四部分：API设计规范

### 4.1 RESTful API设计

#### 4.1.1 基础规范

| 规范 | 说明 |
|------|------|
| 基础URL | `/api/v1` |
| 认证方式 | Bearer Token (JWT) |
| 请求格式 | `application/json` |
| 响应格式 | 统一JSON格式 |
| 编码 | UTF-8 |

#### 4.1.2 响应格式

```json
// 成功响应
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "name": "example"
    },
    "pagination": {
        "page": 1,
        "page_size": 20,
        "total": 100
    }
}

// 错误响应
{
    "code": 400,
    "message": "请求参数错误",
    "errors": [
        {
            "field": "email",
            "message": "邮箱格式不正确"
        }
    ]
}
```

#### 4.1.3 HTTP状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 204 | 删除成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 禁止访问 |
| 404 | 资源不存在 |
| 422 | 业务逻辑错误 |
| 500 | 服务器内部错误 |

### 4.2 API接口清单

#### 4.2.1 认证模块

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /auth/register | 用户注册 |
| POST | /auth/login | 用户登录 |
| POST | /auth/logout | 用户登出 |
| POST | /auth/refresh | 刷新Token |
| POST | /auth/send-code | 发送验证码 |
| POST | /auth/reset-password | 重置密码 |

#### 4.2.2 用户模块

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /users/me | 获取当前用户信息 |
| PUT | /users/me | 更新当前用户信息 |
| PUT | /users/me/password | 修改密码 |
| POST | /users/me/avatar | 上传头像 |

#### 4.2.3 项目模块

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /projects | 获取项目列表 |
| POST | /projects | 创建项目 |
| GET | /projects/{id} | 获取项目详情 |
| PUT | /projects/{id} | 更新项目 |
| DELETE | /projects/{id} | 删除项目 |
| POST | /projects/import | 导入项目 |
| GET | /projects/export | 导出项目 |
| POST | /projects/{id}/favorite | 收藏项目 |
| DELETE | /projects/{id}/favorite | 取消收藏 |
| POST | /projects/{id}/documents | 上传文档 |
| DELETE | /projects/{id}/documents/{doc_id} | 删除文档 |

#### 4.2.4 投资人模块

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /investors | 获取投资人列表 |
| POST | /investors | 创建投资人 |
| GET | /investors/{id} | 获取投资人详情 |
| PUT | /investors/{id} | 更新投资人 |
| DELETE | /investors/{id} | 删除投资人 |
| GET | /investors/{id}/preference | 获取偏好设置 |
| PUT | /investors/{id}/preference | 更新偏好设置 |
| GET | /investors/{id}/contacts | 获取联系人列表 |
| POST | /investors/{id}/contacts | 添加联系人 |
| PUT | /investors/{id}/contacts/{contact_id} | 更新联系人 |
| DELETE | /investors/{id}/contacts/{contact_id} | 删除联系人 |

#### 4.2.5 匹配模块

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /matches/project/{project_id} | 项目匹配投资人 |
| POST | /matches/investor/{investor_id} | 投资人匹配项目 |
| GET | /matches | 获取匹配记录列表 |
| GET | /matches/{id} | 获取匹配详情 |
| GET | /matches/project/{project_id}/history | 项目匹配历史 |
| GET | /matches/investor/{investor_id}/history | 投资人匹配历史 |

#### 4.2.6 字典模块

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /dict/industries | 获取行业列表 |
| GET | /dict/regions | 获取地区列表 |
| GET | /dict/stages | 获取融资阶段列表 |

### 4.3 请求/响应示例

#### 4.3.1 创建项目

```http
POST /api/v1/projects
Authorization: Bearer {token}
Content-Type: application/json

{
    "short_name": "智云科技",
    "company_name": "智云云计算科技有限公司",
    "region_id": 1,
    "industry_id": 5,
    "stage_id": 3,
    "amount_min": 800,
    "amount_max": 1200,
    "valuation": 8000,
    "status": "in_progress"
}

响应 (200):
{
    "code": 200,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_no": "PRJ202602210001",
        "short_name": "智云科技",
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

#### 4.3.2 项目匹配投资人

```http
POST /api/v1/matches/project/1
Authorization: Bearer {token}
Content-Type: application/json

{
    "weights": {
        "industry": 0.30,
        "stage": 0.25,
        "amount": 0.25,
        "history": 0.20
    }
}

响应 (200):
{
    "code": 200,
    "message": "匹配完成",
    "data": {
        "project_id": 1,
        "total": 15,
        "time_cost": 3.2,
        "list": [
            {
                "investor_id": 1,
                "investor_name": "红杉资本",
                "match_score": 85,
                "match_level": "high",
                "industry_pts": 30,
                "stage_pts": 25,
                "amount_pts": 20,
                "history_pts": 10,
                "reason": "专注科技领域投资，与项目行业高度匹配..."
            }
        ]
    }
}
```

---

## 第五部分：AI引擎架构

### 5.1 AI引擎架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                        AI引擎服务架构                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                      API接入层                             │  │
│  │                  FastAPI (端口: 8001)                      │  │
│  └─────────────────────────────┬─────────────────────────────┘  │
│                                │                                │
│  ┌─────────────────────────────▼─────────────────────────────┐  │
│  │                      服务编排层                             │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │  │
│  │  │ MatchService│  │RecommendSvc │  │ VectorService│        │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘        │  │
│  └─────────────────────────────┬─────────────────────────────┘  │
│                                │                                │
│  ┌─────────────────────────────▼─────────────────────────────┐  │
│  │                      算法层                                 │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │  │
│  │  │IndustryMatch│  │ StageMatch  │  │ AmountMatch │        │  │
│  │  │ Algorithm   │  │ Algorithm   │  │ Algorithm   │        │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘        │  │
│  │  ┌─────────────┐  ┌─────────────┐                        │  │
│  │  │HistoryMatch │  │ ReasonGen   │                        │  │
│  │  │ Algorithm   │  │ Service     │                        │  │
│  │  └─────────────┘  └─────────────┘                        │  │
│  └─────────────────────────────┬─────────────────────────────┘  │
│                                │                                │
│  ┌─────────────────────────────▼─────────────────────────────┐  │
│  │                      数据层                                 │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │  │
│  │  │ PostgreSQL  │  │   Milvus    │  │    Redis    │        │  │
│  │  │ (原始数据)  │  │ (向量存储)  │  │ (特征缓存)  │        │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘        │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 匹配算法实现

#### 5.2.1 行业匹配算法

```python
class IndustryMatchAlgorithm:
    """行业匹配算法"""
    
    # 行业亲缘关系映射
    INDUSTRY_RELATION = {
        "科技": ["云计算", "人工智能", "大数据", "物联网"],
        "医疗": ["生物医药", "医疗器械", "医疗服务"],
        "消费": ["食品饮料", "零售", "餐饮"],
    }
    
    def calculate(self, project_industry: int, investor_industries: list) -> int:
        """
        计算行业匹配分数
        完全匹配: 100分
        相关行业: 60-90分
        无关联: 0分
        """
        if not investor_industries:
            return 0
            
        if project_industry in investor_industries:
            return 100
        
        # 查找相关行业
        project_industry_name = self._get_industry_name(project_industry)
        for industry, related in self.INDUSTRY_RELATION.items():
            if project_industry_name in related:
                if industry in investor_industries:
                    return 75  # 相关行业
        
        return 0
```

#### 5.2.2 阶段匹配算法

```python
class StageMatchAlgorithm:
    """融资阶段匹配算法"""
    
    STAGE_ORDER = {
        "天使轮": 1,
        "PreA": 2,
        "A轮": 3,
        "B轮": 4,
        "C轮": 5,
        "D轮及以上": 6,
        "PreIPO": 7
    }
    
    def calculate(self, project_stage: int, investor_stages: list) -> int:
        """
        计算阶段匹配分数
        完全匹配: 100分
        相邻阶段: 80分
        跨度1个阶段: 60分
        跨度2个及以上: 30分
        """
        if not investor_stages:
            return 0
            
        project_order = self.STAGE_ORDER.get(project_stage, 0)
        
        min_distance = float('inf')
        for inv_stage in investor_stages:
            inv_order = self.STAGE_ORDER.get(inv_stage, 0)
            distance = abs(project_order - inv_order)
            min_distance = min(min_distance, distance)
        
        if min_distance == 0:
            return 100
        elif min_distance == 1:
            return 80
        elif min_distance == 2:
            return 60
        else:
            return 30
```

#### 5.2.3 金额匹配算法

```python
class AmountMatchAlgorithm:
    """融资金额匹配算法"""
    
    def calculate(self, project_amount: tuple, investor_amount_range: tuple) -> int:
        """
        计算金额匹配分数
        金额在范围内: 100分
        超出上限<150%: 70分
        低于下限>50%: 70分
        其他: 0分
        """
        if not investor_amount_range:
            return 0
            
        amount_min, amount_max = project_amount
        inv_min, inv_max = investor_amount_range
        
        if amount_min >= inv_min and amount_max <= inv_max:
            return 100
        
        if amount_min > inv_max and amount_min < inv_max * 1.5:
            return 70
        
        if amount_max < inv_min and amount_max > inv_min * 0.5:
            return 70
        
        return 0
```

#### 5.2.4 综合评分计算

```python
class MatchScoreCalculator:
    """综合评分计算器"""
    
    def __init__(self, weights: dict = None):
        self.weights = weights or {
            "industry": 0.30,
            "stage": 0.25,
            "amount": 0.25,
            "history": 0.20
        }
    
    def calculate_total_score(
        self,
        industry_pts: int,
        stage_pts: int,
        amount_pts: int,
        history_pts: int
    ) -> tuple:
        """计算综合分数和优先级"""
        
        total = (
            industry_pts * self.weights["industry"] +
            stage_pts * self.weights["stage"] +
            amount_pts * self.weights["amount"] +
            history_pts * self.weights["history"]
        )
        
        total_score = int(total)
        
        if total_score >= 70:
            level = "high"
        elif total_score >= 40:
            level = "medium"
        else:
            level = "low"
        
        return total_score, level
```

### 5.3 向量检索设计

```python
class VectorService:
    """向量检索服务"""
    
    # 项目特征向量维度
    PROJECT_VECTOR_DIM = 128
    INVESTOR_VECTOR_DIM = 128
    
    async def embed_project(self, project: Project) -> List[float]:
        """生成项目特征向量"""
        features = [
            project.industry_id or 0,
            project.stage_id or 0,
            project.amount_min or 0,
            project.amount_max or 0,
            project.valuation or 0,
        ]
        return self._generate_vector(features, self.PROJECT_VECTOR_DIM)
    
    async def embed_investor(self, investor: Investor) -> List[float]:
        """生成投资人特征向量"""
        pref = investor.preference
        features = [
            pref.industry_ids or [],
            pref.stage_ids or [],
            pref.amount_min or 0,
            pref.amount_max or 0,
        ]
        return self._generate_vector(features, self.INVESTOR_VECTOR_DIM)
    
    async def search_similar(self, vector: List[float], top_k: int = 10) -> List[int]:
        """向量相似度搜索"""
        results = milvus_client.search(
            collection_name="investors",
            data=[vector],
            top_k=top_k,
            metric_type="IP"  # 内积相似度
        )
        return [hit.id for hit in results[0]]
```

---

## 第六部分：部署方案

### 6.1 Docker Compose部署

```yaml
version: '3.8'

services:
  # PostgreSQL数据库
  postgres:
    image: postgres:16-alpine
    container_name: fa-postgres
    environment:
      POSTGRES_USER: fa_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: fa_db
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U fa_user"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis缓存
  redis:
    image: redis:7-alpine
    container_name: fa-redis
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries:5

  # 向量数据库
  milvus:
    image: milvusdb/milvus:v2.3.0
    container_name: fa-milvus
    environment:
      ETCD_ENDPOINTS: etcd:2379
      MINIO_ADDRESS: minio:9000
    volumes:
      - milvus_data:/var/lib/milvus
    ports:
      - "19530:19530"
      - "9091:9091"

  # 对象存储
  minio:
    image: minio/minio:latest
    container_name: fa-minio
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: ${MINIO_USER}
      MINIO_ROOT_PASSWORD: ${MINIO_PASSWORD}
    volumes:
      - minio_data:/data
    ports:
      - "9000:9000"
      - "9001:9001"

  # 后端服务
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: fa-backend
    environment:
      DATABASE_URL: postgresql://fa_user:${DB_PASSWORD}@postgres:5432/fa_db
      REDIS_URL: redis://redis:6379
      MILVUS_URL: milvus:19530
      MINIO_ENDPOINT: minio:9000
      SECRET_KEY: ${SECRET_KEY}
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  # AI引擎服务
  ai-engine:
    build:
      context: ./ai-engine
      dockerfile: Dockerfile
    container_name: fa-ai-engine
    environment:
      DATABASE_URL: postgresql://fa_user:${DB_PASSWORD}@postgres:5432/fa_db
      MILVUS_URL: milvus:19530
    ports:
      - "8001:8001"
    depends_on:
      - milvus

  # 前端服务
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: fa-frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend

  # Nginx反向代理
  nginx:
    image: nginx:1.25-alpine
    container_name: fa-nginx
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - frontend
      - backend

volumes:
  postgres_data:
  redis_data:
  milvus_data:
  minio_data:
```

### 6.2 环境配置

```bash
# .env 文件配置
# 数据库
DB_PASSWORD=YourSecurePassword123!

# Redis
REDIS_PASSWORD=YourRedisPassword

# MinIO
MINIO_USER=minioadmin
MINIO_PASSWORD=minioadmin

# JWT
SECRET_KEY=YourSuperSecretKeyForJWTToken

# 其他
DEBUG=false
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 6.3 Nginx配置

```nginx
events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    upstream frontend {
        server frontend:3000;
    }

    upstream backend {
        server backend:8000;
    }

    # 前端静态资源
    server {
        listen 80;
        server_name localhost;

        # 前端应用
        location / {
            proxy_pass http://frontend;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection 'upgrade';
            proxy_set_header Host $host;
            proxy_cache_bypass $http_upgrade;
        }

        # 后端API
        location /api/ {
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # WebSocket支持
        location /ws/ {
            proxy_pass http://backend;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
            proxy_set_header Host $host;
        }
    }
}
```

---

## 第七部分：安全与监控

### 7.1 安全设计

#### 7.1.1 认证与授权

```python
# JWT配置
class JWTSettings:
    SECRET_KEY = os.getenv("SECRET_KEY")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    REFRESH_TOKEN_EXPIRE_DAYS = 7

# 权限装饰器
def require_permission(permission: str):
    """权限校验装饰器"""
    async def dependency(current_user: User = Depends(get_current_user)):
        if not current_user.has_permission(permission):
            raise HTTPException(status_code=403, detail="权限不足")
        return current_user
    return dependency
```

#### 7.1.2 数据安全

| 安全措施 | 说明 |
|----------|------|
| HTTPS传输 | 全站强制HTTPS |
| 密码加密 | bcrypt哈希存储 |
| SQL注入防护 | ORM参数化查询 |
| XSS防护 | 输入过滤+输出转义 |
| CSRF防护 | Token验证 |
| 敏感信息脱敏 | 手机号/邮箱部分隐藏 |

### 7.2 监控设计

#### 7.2.1 监控指标

| 指标类型 | 指标名称 | 告警阈值 |
|----------|----------|----------|
| 业务 | API请求量 | - |
| 业务 | API响应时间 | >2s |
| 业务 | 匹配计算时间 | >5s |
| 系统 | CPU使用率 | >80% |
| 系统 | 内存使用率 | >85% |
| 系统 | 磁盘使用率 | >90% |
| 数据库 | 连接数 | >80% |
| 数据库 | 查询耗时 | >1s |

#### 7.2.2 日志规范

```python
import logging
from structlog import structlog

# 结构化日志配置
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.JSONRenderer()
    ],
    wrapper_class=structlog.stdlib.BoundLogger,
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
)

logger = structlog.get_logger()
```

---

## 第八部分：项目目录结构

```
fa-system/
├── docs/
│   └── design/
│       ├── 需求梳理与分析.md
│       ├── 详细设计文档.md
│       ├── 原型设计.md
│       └── 技术架构设计.md
│
├── frontend/                    # 前端项目
│   ├── src/
│   │   ├── api/               # API接口定义
│   │   ├── components/        # 公共组件
│   │   ├── pages/            # 页面组件
│   │   ├── stores/           # 状态管理
│   │   ├── hooks/            # 自定义Hooks
│   │   ├── utils/            # 工具函数
│   │   ├── types/            # TypeScript类型
│   │   └── styles/           # 全局样式
│   ├── public/
│   ├── next.config.js
│   ├── tsconfig.json
│   ├── package.json
│   └── Dockerfile
│
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── api/              # API路由
│   │   │   ├── v1/
│   │   │   │   ├── auth.py
│   │   │   │   ├── users.py
│   │   │   │   ├── projects.py
│   │   │   │   ├── investors.py
│   │   │   │   ├── matches.py
│   │   │   │   └── dict.py
│   │   │   └── deps.py       # 依赖注入
│   │   ├── core/             # 核心配置
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── database.py
│   │   ├── models/           # SQLAlchemy模型
│   │   │   ├── user.py
│   │   │   ├── project.py
│   │   │   ├── investor.py
│   │   │   └── match.py
│   │   ├── schemas/          # Pydantic模型
│   │   ├── services/         # 业务逻辑
│   │   ├── tasks/            # 异步任务
│   │   └── utils/            # 工具函数
│   ├── alembic/              # 数据库迁移
│   ├── tests/                # 测试
│   ├── requirements.txt
│   ├── main.py
│   └── Dockerfile
│
├── ai-engine/                  # AI引擎项目
│   ├── app/
│   │   ├── api/              # API路由
│   │   ├── services/         # 服务层
│   │   │   ├── match_service.py
│   │   │   ├── vector_service.py
│   │   │   └── reason_service.py
│   │   ├── algorithms/       # 算法实现
│   │   │   ├── industry_match.py
│   │   │   ├── stage_match.py
│   │   │   ├── amount_match.py
│   │   │   └── score_calculator.py
│   │   ├── models/           # 模型定义
│   │   └── utils/            # 工具函数
│   ├── tests/                # 测试
│   ├── requirements.txt
│   ├── main.py
│   └── Dockerfile
│
├── deploy/                     # 部署配置
│   ├── docker/
│   │   ├── docker-compose.yml
│   │   ├── postgres.env
│   │   ├── backend.Dockerfile
│   │   ├── frontend.Dockerfile
│   │   └── ai.Dockerfile
│   ├── nginx/
│   │   └── nginx.conf
│   └── scripts/
│       └── init_db.sh
│
└── .env.example               # 环境变量示例
```

---

## 附录：技术选型理由

| 组件 | 选型 | 理由 |
|------|------|------|
| 前端框架 | React+Next.js | 生态丰富、服务端渲染支持SEO |
| UI组件库 | Ant Design | 企业级组件、完整的设计规范 |
| 后端框架 | FastAPI | 高性能、自动API文档、异步支持 |
| 数据库 | PostgreSQL | 关系型数据强一致、JSON支持 |
| 缓存 | Redis | 高性能、丰富的数据结构 |
| 向量数据库 | Milvus | 开源、高性能、成熟稳定 |
| 对象存储 | MinIO | S3兼容、私有部署 |
| 深度学习 | PyTorch | 生态丰富、易于开发 |
| 机器学习 | Scikit-learn | 算法丰富、易于使用 |
| 容器化 | Docker | 环境一致、快速部署 |
| 异步任务 | Celery | Python标准、分布式支持 |

---

**文档结束**
