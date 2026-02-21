# FA业务系统 - 详细设计文档

## 文档信息
- **版本**：V1.0
- **日期**：2026年2月21日
- **状态**：初稿

---

## 第一部分：用户故事拆解

### 模块一：智能项目库管理

#### 1.1 项目信息管理

**US001 - 创建项目**
```
作为FA用户，我需要创建一个新项目并填写完整的基本信息，以便记录和管理我的融资项目。

验收标准：
- [ ] 能够填写项目编号（系统自动生成或手动输入）
- [ ] 能够填写项目简称（必填，2-20字符）
- [ ] 能够选择地域（省/市二级联动）
- [ ] 能够填写公司全称（必填）
- [ ] 能够选择行业分类（单选/多选）
- [ ] 能够选择融资阶段（天使/早中期/中后期/PreIPO）
- [ ] 能够填写融资金额（数字，单位：万元/万元区间）
- [ ] 能够填写项目估值（数字，单位：万元）
- [ ] 能够填写已投机构（多个，以逗号分隔）
- [ ] 能够填写上一轮融资金额
- [ ] 能够填写上一轮项目估值
- [ ] 能够填写返投相关要求
- [ ] 能够填写历史财务数据
- [ ] 能够选择项目对接状态
- [ ] 能够选择是否FA协议
- [ ] 能够选择项目状态（潜在/跟进中/已暂停/已完成）
- [ ] 能够填写备注信息
- [ ] 能够上传项目相关文档（PDF/Word/Excel/图片）
- [ ] 保存成功后返回项目详情页
- [ ] 保存成功后显示成功提示
```

**US002 - 编辑项目**
```
作为FA用户，我需要编辑已有项目的信息，以便更新项目状态或修正错误信息。

验收标准：
- [ ] 能够在项目列表页点击编辑按钮进入编辑页面
- [ ] 能够修改所有可编辑字段
- [ ] 修改保存后显示成功提示
- [ ] 修改保存后数据正确更新
- [ ] 取消编辑返回项目详情页，数据未修改
```

**US003 - 删除项目**
```
作为FA用户，我需要删除不需要的项目，以便保持项目库的整洁。

验收标准：
- [ ] 能够在项目详情页点击删除按钮
- [ ] 删除前弹出确认框
- [ ] 确认删除后项目从列表中移除
- [ ] 删除后显示成功提示
```

**US004 - 查看项目列表**
```
作为FA用户，我需要查看所有项目列表，以便快速了解项目概况。

验收标准：
- [ ] 列表默认按创建时间倒序排列
- [ ] 每页显示10/20/50条记录可选
- [ ] 显示项目简称、地域、行业、融资阶段、融资金额、项目状态
- [ ] 支持分页导航
- [ ] 点击项目行可进入项目详情页
```

**US005 - 导入项目**
```
作为FA用户，我需要批量导入项目数据，以便快速初始化项目库。

验收标准：
- [ ] 支持Excel格式文件上传（.xlsx/.xls）
- [ ] 提供导入模板下载
- [ ] 支持字段映射配置
- [ ] 导入前显示数据预览
- [ ] 导入过程显示进度条
- [ ] 导入完成后显示成功/失败统计
- [ ] 导入失败时显示错误详情
```

**US006 - 导出项目**
```
作为FA用户，我需要导出项目数据，以便进行离线分析或备份。

验收标准：
- [ ] 支持导出为Excel格式
- [ ] 支持全量导出
- [ ] 支持条件导出（筛选后的数据）
- [ ] 导出字段可配置
- [ ] 导出文件自动命名为"项目库_日期.xlsx"
```

---

#### 1.2 项目筛选与搜索

**US007 - 多维度筛选**
```
作为FA用户，我需要通过多维度筛选项目，以便快速找到目标项目。

验收标准：
- [ ] 支持按行业筛选（单选/多选）
- [ ] 支持按地域筛选（省/市/区三级联动）
- [ ] 支持按融资阶段筛选
- [ ] 支持按融资金额范围筛选
- [ ] 支持按项目状态筛选
- [ ] 支持多条件组合筛选
- [ ] 筛选条件可重置
- [ ] 筛选结果实时更新
```

**US008 - 关键词搜索**
```
作为FA用户，我需要通过关键词搜索项目，以便快速定位目标项目。

验收标准：
- [ ] 支持按项目名称搜索
- [ ] 支持按公司名称搜索
- [ ] 支持按项目简称搜索
- [ ] 搜索结果实时显示
- [ ] 支持搜索历史记录
- [ ] 支持清空搜索条件
```

**US009 - 智能标签**
```
作为FA用户，我需要为项目打标签，以便更好地分类和管理项目。

验收标准：
- [ ] 支持自定义标签
- [ ] 支持为项目添加多个标签
- [ ] 支持按标签筛选项目
- [ ] 支持管理标签（增删改查）
- [ ] 标签颜色可自定义
```

**US010 - 收藏/关注项目**
```
作为FA用户，我需要收藏或关注特定项目，以便快速访问重要项目。

验收标准：
- [ ] 支持收藏项目
- [ ] 支持取消收藏
- [ ] 收藏列表独立展示
- [ ] 收藏状态在项目列表中可见
```

---

### 模块二：智能投资人库管理

#### 2.1 投资人信息管理

**US011 - 创建投资人/投资机构**
```
作为FA用户，我需要创建投资人或投资机构信息，以便建立投资人数据库。

验收标准：
- [ ] 能够填写机构名称（必填）
- [ ] 能够填写机构简称
- [ ] 能够选择机构类型（VC/PE/天使/产业资本/其他）
- [ ] 能够填写成立时间
- [ ] 能够填写管理规模
- [ ] 能够填写总部地址
- [ ] 能够填写机构简介
- [ ] 能够配置行业偏好（多选）
- [ ] 能够配置地域偏好
- [ ] 能够配置投资阶段偏好（多选）
- [ ] 能够配置单笔投资金额范围
- [ ] 能够添加联系人信息（姓名、职位、电话、邮箱、微信）
- [ ] 能够标注关系强度（1-5星）
- [ ] 能够上传机构Logo
- [ ] 能够上传机构介绍文档
```

**US012 - 编辑投资人信息**
```
作为FA用户，我需要编辑投资人信息，以便更新数据。

验收标准：
- [ ] 能够在投资人详情页编辑信息
- [ ] 支持修改所有可编辑字段
- [ ] 保存后数据正确更新
```

**US013 - 删除投资人**
```
作为FA用户，我需要删除投资人信息，以便清理无效数据。

验收标准：
- [ ] 删除前弹出确认框
- [ ] 确认后投资人从列表中移除
```

**US014 - 查看投资人列表**
```
作为FA用户，我需要查看投资人列表，以便了解投资人资源。

验收标准：
- [ ] 列表按名称字母/创建时间排列
- [ ] 每页显示10/20/50条可选
- [ ] 显示机构名称、类型、偏好行业、关系强度
- [ ] 支持分页导航
```

#### 2.2 投资人网络分析

**US015 - 投资历史分析**
```
作为FA用户，我需要查看投资机构的投资历史，以便了解其投资偏好。

验收标准：
- [ ] 显示机构历史投资项目列表
- [ ] 显示投资时间轴
- [ ] 显示行业分布统计
- [ ] 显示投资阶段分布
- [ ] 显示单笔投资金额分布
```

**US016 - 投资活跃度监控**
```
作为FA用户，我需要监控投资机构的活跃度，以便判断合作可行性。

验收标准：
- [ ] 显示最近投资时间
- [ ] 显示年度投资项目数量
- [ ] 显示活跃度评分
- [ ] 支持按活跃度排序
```

---

### 模块三：AI智能匹配引擎

#### 3.1 发起匹配

**US017 - 项目匹配投资人**
```
作为FA用户，我需要为特定项目匹配合适的投资人，以便提高融资效率。

验收标准：
- [ ] 选择目标项目
- [ ] 发起匹配请求
- [ ] 显示匹配进度
- [ ] 匹配完成后显示结果列表
- [ ] 匹配时间不超过5秒
```

**US018 - 投资人匹配项目**
```
作为FA用户，我需要为特定投资人匹配合适的项目，以便推送精准项目。

验收标准：
- [ ] 选择目标投资人
- [ ] 发起匹配请求
- [ ] 显示匹配进度
- [ ] 匹配完成后显示结果列表
```

#### 3.2 匹配算法

**US019 - 行业匹配度计算**
```
系统需要根据项目行业与投资人偏好行业计算匹配度。

算法说明：
- 完全匹配 = 100分
- 行业相关度（根据行业知识图谱）= 60-90分
- 无关联 = 0分
```

**US020 - 投资阶段兼容性分析**
```
系统需要根据项目融资阶段与投资人偏好阶段计算匹配度。

算法说明：
- 完全匹配 = 100分
- 相邻阶段 = 80分
- 跨度1个阶段 = 60分
- 跨度2个及以上阶段 = 30分
```

**US021 - 金额范围匹配**
```
系统需要根据项目融资金额与投资人偏好金额范围计算匹配度。

算法说明：
- 金额在偏好范围内 = 100分
- 金额超出上限但 < 150% = 70分
- 金额低于下限但 > 50% = 70分
- 其他 = 0分
```

**US022 - 历史投资相关性分析**
```
系统需要根据投资人的历史投资记录计算与项目的相关性。

算法说明：
- 曾投资同行业项目 = 80-100分（根据投资数量）
- 曾投资相关行业 = 50-70分
- 无历史投资 = 50分（基线）
```

#### 3.3 匹配结果展示

**US023 - 匹配结果列表**
```
作为FA用户，我需要查看匹配结果列表，以便选择目标投资人。

验收标准：
- [ ] 显示匹配度评分（0-100分，保留整数）
- [ ] 按匹配度降序排列
- [ ] 显示推荐优先级（高/中/低）
- [ ] 显示关键匹配点（行业匹配/阶段匹配/金额匹配等）
- [ ] 显示推荐理由
- [ ] 支持筛选推荐优先级
- [ ] 支持按匹配度排序
```

**US024 - 匹配详情**
```
作为FA用户，我需要查看匹配详情，以便了解匹配原因。

验收标准：
- [ ] 显示综合匹配分数
- [ ] 显示各维度匹配分数（行业、阶段、金额、历史）
- [ ] 显示关键匹配点列表
- [ ] 显示推荐理由文本
- [ ] 显示投资人基本信息
- [ ] 显示联系人信息
```

---

### 模块四：基础用户权限系统

**US025 - 用户注册**
```
作为新用户，我需要注册账号，以便使用系统功能。

验收标准：
- [ ] 支持手机号注册
- [ ] 支持邮箱注册
- [ ] 密码强度验证（至少8位，含数字和字母）
- [ ] 发送验证码（短信/邮箱）
- [ ] 验证码有效期验证
- [ ] 注册成功后自动登录
```

**US026 - 用户登录**
```
作为已注册用户，我需要登录系统，以便使用功能。

验收标准：
- [ ] 支持手机号/邮箱+密码登录
- [ ] 支持验证码登录
- [ ] 支持记住我功能
- [ ] 登录失败显示错误提示
- [ ] 登录失败5次后需要验证码
```

**US027 - 权限控制**
```
系统需要控制用户权限，以保证数据安全。

权限说明：
- 普通用户：可管理自己的项目、投资人和匹配记录
- 管理员：可管理所有数据、用户权限、系统配置
```

---

## 第二部分：数据库设计

### 2.1 ER图设计

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    用户     │       │    项目     │       │   投资人    │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ id (PK)     │       │ id (PK)     │       │ id (PK)     │
│ username    │       │ user_id (FK)│       │ user_id (FK)│
│ password    │──────<│ project_no  │       │ name        │
│ email       │       │ short_name  │       │ short_name  │
│ phone       │       │ company_name│       │ type        │
│ role        │       │ region_id   │       │ logo        │
│ status      │       │ industry_id │       │ founded_year│
│ created_at  │       │ stage_id    │       │ scale       │
│ updated_at  │       │ amount      │       │ address     │
└─────────────┘       │ valuation   │       │ description │
                      │ previous_amt│       │ created_at  │
┌─────────────┐       │ prev_valuat │       │ updated_at  │
│   项目标签   │       │ has_fa_agree│      └──────┬──────┘
├─────────────┤       │ status      │              │
│ id (PK)     │       │ created_at  │       ┌──────┴──────┐
│ project_id  │       │ updated_at  │       │ 投资人偏好   │
│ tag_name    │       └──────┬──────┘       ├─────────────┤
│ tag_color   │              │              │ id (PK)     │
└──────┬──────┘       ┌──────┴──────┐       │ investor_id │
       │              │   项目文档   │       │ industry_ids│
       │              ├─────────────┤       │ region_ids  │
       │              │ id (PK)     │       │ stage_ids   │
       │              │ project_id   │       │ amount_min  │
       │              │ file_name    │       │ amount_max  │
       │              │ file_url     │       │ created_at  │
       │              │ file_type    │       └─────────────┘
       │              │ file_size    │
       │              │ uploaded_at  │
       │              └──────────────┘
       │
       │              ┌─────────────┐       ┌─────────────┐
       │              │   匹配记录   │       │   联系人    │
       │              ├─────────────┤       ├─────────────┤
       └────────────<│ id (PK)     │       │ id (PK)     │
                      │ project_id  │       │ investor_id │
                      │ investor_id │<──────│ name        │
                      │ match_score │       │ position    │
                      │ match_level │       │ phone       │
                      │ industry_pts│       │ email       │
                      │ stage_pts   │       │ wechat      │
                      │ amount_pts  │       │ relation_lvl│
                      │ history_pts │       │ created_at  │
                      │ reason      │       └─────────────┘
                      │ created_at  │
                      └─────────────┘
```

### 2.2 数据库表结构

#### 用户表 (users)
```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20) UNIQUE,
    role ENUM('user', 'admin') DEFAULT 'user',
    status ENUM('active', 'inactive', 'deleted') DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
```

#### 项目表 (projects)
```sql
CREATE TABLE projects (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    project_no VARCHAR(50) NOT NULL UNIQUE,
    short_name VARCHAR(50) NOT NULL,
    company_name VARCHAR(200) NOT NULL,
    region_id BIGINT,
    industry_id BIGINT,
    stage_id BIGINT,
    amount DECIMAL(15,2),
    valuation DECIMAL(15,2),
    previous_amount DECIMAL(15,2),
    previous_valuation DECIMAL(15,2),
    invested_companies VARCHAR(500),
    return_investment TEXT,
    historical_finance TEXT,
    connection_status VARCHAR(50),
    has_fa_agreement BOOLEAN DEFAULT FALSE,
    status ENUM('potential', 'in_progress', 'paused', 'completed') DEFAULT 'potential',
    remark TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

#### 项目标签表 (project_tags)
```sql
CREATE TABLE project_tags (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    project_id BIGINT NOT NULL,
    tag_name VARCHAR(50) NOT NULL,
    tag_color VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);
```

#### 项目文档表 (project_documents)
```sql
CREATE TABLE project_documents (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    project_id BIGINT NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_url VARCHAR(500) NOT NULL,
    file_type VARCHAR(50),
    file_size BIGINT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);
```

#### 投资人表 (investors)
```sql
CREATE TABLE investors (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    name VARCHAR(200) NOT NULL,
    short_name VARCHAR(100),
    type ENUM('vc', 'pe', 'angel', 'corporate', 'other'),
    logo VARCHAR(500),
    founded_year INT,
    scale VARCHAR(100),
    address VARCHAR(300),
    description TEXT,
    is_favorited BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

#### 投资人偏好表 (investor_preferences)
```sql
CREATE TABLE investor_preferences (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    investor_id BIGINT NOT NULL,
    industry_ids JSON,
    region_ids JSON,
    stage_ids JSON,
    amount_min DECIMAL(15,2),
    amount_max DECIMAL(15,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (investor_id) REFERENCES investors(id) ON DELETE CASCADE
);
```

#### 联系人表 (contacts)
```sql
CREATE TABLE contacts (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    investor_id BIGINT NOT NULL,
    name VARCHAR(100) NOT NULL,
    position VARCHAR(100),
    phone VARCHAR(20),
    email VARCHAR(100),
    wechat VARCHAR(100),
    relation_level INT DEFAULT 3 CHECK (relation_level BETWEEN 1 AND 5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (investor_id) REFERENCES investors(id) ON DELETE CASCADE
);
```

#### 匹配记录表 (match_records)
```sql
CREATE TABLE match_records (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    project_id BIGINT NOT NULL,
    investor_id BIGINT NOT NULL,
    match_score INT NOT NULL,
    match_level ENUM('high', 'medium', 'low') DEFAULT 'medium',
    industry_pts INT DEFAULT 0,
    stage_pts INT DEFAULT 0,
    amount_pts INT DEFAULT 0,
    history_pts INT DEFAULT 0,
    reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
    FOREIGN KEY (investor_id) REFERENCES investors(id) ON DELETE CASCADE,
    UNIQUE KEY uk_project_investor (project_id, investor_id)
);
```

#### 字典表（行业、地区、阶段）
```sql
-- 融资阶段字典
-- 1: 天使轮, 2: 早中期, 3: 中后期, 4: PreIPO
CREATE TABLE dict_stages (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,  -- 天使轮/早中期/中后期/PreIPO
    sort_order INT DEFAULT 0
);

-- 行业字典
CREATE TABLE dict_industries (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    parent_id BIGINT DEFAULT 0,
    level INT DEFAULT 1,
    sort_order INT DEFAULT 0
);

-- 地区字典
CREATE TABLE dict_regions (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    parent_id BIGINT DEFAULT 0,
    level INT DEFAULT 1,
    sort_order INT DEFAULT 0
);

---

## 第三部分：API接口设计

### 3.1 接口规范

- **基础URL**：`/api/v1`
- **认证方式**：Bearer Token (JWT)
- **请求格式**：`application/json`
- **响应格式**：
```json
{
    "code": 200,
    "message": "success",
    "data": {}
}
```

### 3.2 用户模块

#### 注册
```
POST /auth/register
请求体：
{
    "username": "string",
    "password": "string",
    "email": "string",
    "phone": "string"
}
响应：
{
    "code": 200,
    "message": "注册成功",
    "data": {
        "user_id": 1,
        "token": "xxx"
    }
}
```

#### 登录
```
POST /auth/login
请求体：
{
    "account": "string",
    "password": "string"
}
响应：
{
    "code": 200,
    "message": "登录成功",
    "data": {
        "user_id": 1,
        "username": "xxx",
        "token": "xxx",
        "role": "user"
    }
}
```

### 3.3 项目模块

#### 创建项目
```
POST /projects
请求头：Authorization: Bearer {token}
请求体：
{
    "short_name": "项目简称",
    "company_name": "公司全称",
    "region_id": 1,
    "industry_id": 1,
    "stage_id": 1,
    "amount": 1000,
    "valuation": 5000,
    "status": "potential",
    ...
}
响应：
{
    "code": 200,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_no": "PRJ202602210001"
    }
}
```

#### 项目列表
```
GET /projects
请求参数：
- page: 1
- page_size: 20
- industry_id: 1
- region_id: 1
- stage_id: 1
- status: potential
- keyword: 关键词
响应：
{
    "code": 200,
    "message": "success",
    "data": {
        "list": [...],
        "total": 100,
        "page": 1,
        "page_size": 20
    }
}
```

#### 项目详情
```
GET /projects/{id}
响应：
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_no": "PRJ202602210001",
        "short_name": "项目简称",
        ...
    }
}
```

#### 更新项目
```
PUT /projects/{id}
请求体：{...}
响应：{...}
```

#### 删除项目
```
DELETE /projects/{id}
响应：
{
    "code": 200,
    "message": "删除成功"
}
```

#### 导入项目
```
POST /projects/import
请求体：multipart/form-data (file)
响应：
{
    "code": 200,
    "message": "导入成功",
    "data": {
        "success_count": 95,
        "fail_count": 5,
        "errors": [...]
    }
}
```

#### 导出项目
```
GET /projects/export
请求参数：filters...
响应：文件下载
```

### 3.4 投资人模块

#### 创建投资人
```
POST /investors
请求体：
{
    "name": "机构名称",
    "short_name": "机构简称",
    "type": "vc",
    "preferences": {
        "industry_ids": [1, 2],
        "region_ids": [1],
        "stage_ids": [1, 2],
        "amount_min": 100,
        "amount_max": 1000
    },
    "contacts": [
        {
            "name": "张三",
            "position": "投资经理",
            "phone": "13800138000",
            "email": "zhangsan@example.com"
        }
    ]
}
响应：{...}
```

#### 投资人列表
```
GET /investors
请求参数：page, page_size, type, keyword, ...
响应：{...}
```

#### 投资人详情
```
GET /investors/{id}
响应：{...}
```

### 3.5 匹配模块

#### 项目匹配投资人
```
POST /matches/project/{project_id}
响应：
{
    "code": 200,
    "message": "匹配完成",
    "data": {
        "list": [
            {
                "investor_id": 1,
                "investor_name": "xxx",
                "match_score": 85,
                "match_level": "high",
                "industry_pts": 30,
                "stage_pts": 25,
                "amount_pts": 20,
                "history_pts": 10,
                "reason": "行业匹配度高..."
            }
        ],
        "total": 50
    }
}
```

#### 匹配详情
```
GET /matches/{id}
响应：
{
    "code": 200,
    "data": {
        "project": {...},
        "investor": {...},
        "match_score": 85,
        "dimensions": {
            "industry": {"score": 30, "match": true},
            "stage": {"score": 25, "match": true},
            "amount": {"score": 20, "match": true},
            "history": {"score": 10, "match": false}
        },
        "reason": "该投资人专注早期科技项目..."
    }
}
```

---

## 第四部分：技术架构设计

### 4.1 系统架构图

```
┌─────────────────────────────────────────────────────────────┐
│                      客户端层                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │   Web端     │  │   移动端    │  │   小程序    │          │
│  │ React+TS    │  │ React Native│  │   Taro      │          │
│  └─────────────┘  └─────────────┘  └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      网关层                                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Nginx (负载均衡、SSL终端、静态资源服务)             │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      应用层 (Docker容器)                     │
│  ┌────────────────┐  ┌────────────────┐                  │
│  │   前端服务      │  │   后端服务      │                  │
│  │   Node.js      │  │   FastAPI      │                  │
│  └────────────────┘  └────────────────┘                  │
│  ┌────────────────┐  ┌────────────────┐                  │
│  │   AI推理服务    │  │   定时任务     │                  │
│  │   (Python)     │  │   Celery       │                  │
│  └────────────────┘  └────────────────┘                  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      数据层                                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐      │
│  │PostgreSQL│ │  Redis   │ │ 向量数据库│ │ 对象存储  │      │
│  │ (主数据)  │ │ (缓存)   │ │ (Milvus) │ │ (MinIO)  │      │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘      │
└─────────────────────────────────────────────────────────────┘
```

### 4.2 目录结构

```
fa-system/
├── frontend/                    # 前端项目
│   ├── src/
│   │   ├── api/               # API接口
│   │   ├── components/       # 公共组件
│   │   ├── pages/            # 页面
│   │   ├── stores/           # 状态管理
│   │   ├── utils/            # 工具函数
│   │   └── styles/           # 样式
│   └── package.json
│
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── api/              # API路由
│   │   ├── core/             # 核心配置
│   │   ├── models/           # 数据模型
│   │   ├── schemas/          # Pydantic模型
│   │   ├── services/         # 业务逻辑
│   │   ├── tasks/            # 异步任务
│   │   └── utils/            # 工具函数
│   ├── alembic/              # 数据库迁移
│   ├── tests/                # 测试
│   ├── requirements.txt
│   └── main.py
│
├── ai-engine/                  # AI引擎
│   ├── models/                # 模型定义
│   ├── match/                 # 匹配算法
│   ├── recommend/             # 推荐算法
│   ├── vector/                # 向量处理
│   └── requirements.txt
│
├── deploy/                     # 部署配置
│   ├── docker/
│   │   ├── docker-compose.yml
│   │   ├── backend.Dockerfile
│   │   ├── frontend.Dockerfile
│   │   └── ai.Dockerfile
│   └── nginx/
│
└── docs/                       # 文档
    └── api/
```

### 4.3 核心模块设计

#### AI匹配引擎架构
```
┌─────────────────────────────────────────────┐
│              匹配请求入口                     │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│           特征提取层                         │
│  - 项目特征提取                              │
│  - 投资人偏好提取                            │
│  - 历史数据提取                              │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│           匹配计算层                         │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐    │
│  │ 行业匹配  │ │ 阶段匹配  │ │ 金额匹配  │    │
│  │ 模块      │ │ 模块      │ │ 模块      │    │
│  └──────────┘ └──────────┘ └──────────┘    │
│  ┌──────────┐ ┌──────────┐                 │
│  │ 历史匹配  │ │ 网络加成  │                 │
│  │ 模块      │ │ 模块      │                 │
│  └──────────┘ └──────────┘                 │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│           结果生成层                         │
│  - 综合评分计算                              │
│  - 优先级排序                                │
│  - 推荐理由生成                              │
└─────────────────────────────────────────────┘
```

---

## 第五部分：页面设计

### 5.1 页面结构

| 页面 | 路径 | 描述 |
|------|------|------|
| 登录/注册 | /login, /register | 用户认证 |
| 首页 | / | 仪表盘，展示关键数据 |
| 项目库 | /projects | 项目列表、筛选、搜索 |
| 项目详情 | /projects/:id | 项目详情、编辑 |
| 项目新建/编辑 | /projects/create, /projects/:id/edit | 项目表单 |
| 投资人库 | /investors | 投资人列表 |
| 投资人详情 | /investors/:id | 投资人详情 |
| 投资人新建/编辑 | /investors/create, /investors/:id/edit | 投资人表单 |
| 智能匹配 | /matches | 匹配结果列表 |
| 匹配详情 | /matches/:id | 匹配详情 |
| 发起匹配 | /matches/create | 选择项目/投资人发起匹配 |
| 个人设置 | /settings | 用户设置 |

### 5.2 核心页面布局

**项目列表页布局**
```
┌──────────────────────────────────────────────────────────┐
│  顶部导航栏（logo、搜索、用户信息）                        │
├────────────┬─────────────────────────────────────────────┤
│            │  工具栏（新建、导入、导出、视图切换）         │
│  左侧筛选   ├─────────────────────────────────────────────┤
│  面板       │                                             │
│            │  项目列表表格                                │
│  - 行业     │  ┌────┬────────┬─────┬─────┬────┬────────┐ │
│  - 地域     │  │状态│ 项目名 │行业 │阶段 │金额│ 操作   │ │
│  - 阶段     │  ├────┼────────┼─────┼─────┼────┼────────┤ │
│  - 状态     │  │    │        │    │     │    │        │ │
│            │  │    │        │    │     │    │        │ │
│            │  └────┴────────┴─────┴─────┴────┴────────┘ │
│            ├─────────────────────────────────────────────┤
│            │  分页导航                                     │
└────────────┴─────────────────────────────────────────────┘
```

**匹配结果页布局**
```
┌──────────────────────────────────────────────────────────┐
│  顶部导航栏                                              │
├──────────────────────────────────────────────────────────┤
│  匹配对象信息（项目名称、行业、阶段、金额）                │
├──────────────────────────────────────────────────────────┤
│  ┌────────────────────────┐  ┌────────────────────────┐ │
│  │  筛选条件               │  │  匹配结果列表           │ │
│  │  □ 高优先级             │  │  ┌──────────────────┐  │ │
│  │  □ 中优先级             │  │  │ 85分  AAA机构    │  │ │
│  │  □ 低优先级             │  │  │ 行业匹配 阶段匹配 │  │ │
│  │                        │  │  │ "专注早期科技..."│  │ │
│  │                        │  │  └──────────────────┘  │ │
│  │                        │  │  ┌──────────────────┐  │ │
│  │                        │  │  │ 72分  BBB资本    │  │ │
│  │                        │  │  └──────────────────┘  │ │
│  └────────────────────────┘  └────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

---

## 第六部分：验收标准汇总

### 6.1 MVP验收标准

| 模块 | 功能 | 验收标准 |
|------|------|----------|
| 项目管理 | 创建项目 | 所有字段正确保存，响应时间<1秒 |
| 项目管理 | 项目列表 | 分页加载正确，筛选功能正常 |
| 项目管理 | 导入导出 | Excel格式正确处理 |
| 投资人管理 | 创建投资人 | 偏好配置正确保存 |
| 投资人管理 | 投资人列表 | 列表展示正确 |
| AI匹配 | 项目匹配投资人 | 匹配时间<5秒，结果准确 |
| AI匹配 | 匹配结果展示 | 分数计算正确，排序正确 |
| 用户系统 | 注册登录 | 流程正常，token有效 |
| 用户系统 | 权限控制 | 数据隔离正确 |

### 6.2 性能指标

| 指标 | 目标值 | 测试方法 |
|------|--------|----------|
| 页面加载时间 | <3秒 | Lighthouse |
| API响应时间 | <2秒 | API测试 |
| 匹配计算时间 | <5秒 | 计时测试 |
| 并发支持 | 50用户 | 压力测试 |
| 系统可用性 | 99% | 监控统计 |

---

**文档结束**
