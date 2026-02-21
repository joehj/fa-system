# FA业务系统 - 数据库ER图设计

## 文档信息
- **版本**：V1.0
- **日期**：2026年2月21日
- **状态**：数据库设计初稿

---

## 第一部分：ER图设计

### 1.1 核心实体概览

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                    FA业务系统 ER图                                        │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│    ┌─────────┐                              ┌─────────┐                                 │
│    │  用户   │ 1                        *  │  项目   │                                 │
│    │  Users  │─────────────────────────────│Projects │                                 │
│    └─────────┘                              └────┬────┘                                 │
│         │                                         │                                      │
│         │                                         │ 1                                    │
│         │                                         ▼                                      │
│    ┌────┴────┐                              ┌─────────┐                                 │
│    │ 项目标签 │ *                          │ 项目文档│ *                                │
│    │PrjTags  │─────────────────────────────│PrjDocs │                                 │
│    └─────────┘                              └─────────┘                                 │
│                                                                                         │
│    ┌──────────────────────────────────────────────────────────────────────┐            │
│    │                              匹配记录                                  │            │
│    │                           MatchRecords                                │            │
│    │    ┌─────────────┐                         ┌─────────────┐         │            │
│    │    │    项目      │ 1          *            │   投资人    │ 1       │            │
│    │    │  Project    │─────────────────────────│  Investor   │         │            │
│    │    └─────────────┘                         └──────┬──────┘         │            │
│    │                                                      │                │            │
│    │                                     ┌───────────────┴───────────────┐ │            │
│    │                                     │                               │ │            │
│    │                                     ▼                               ▼ │            │
│    │                              ┌─────────────┐                 ┌──────────┐         │
│    │                              │ 投资人偏好  │ *               │  联系人  │ *        │
│    │                              │InvPrefs     │─────────────────│ Contacts │         │
│    │                              └─────────────┘                 └──────────┘         │
│    │                                                                            │       │
│    └────────────────────────────────────────────────────────────────────────────┘       │
│                                                                                         │
│    ┌─────────────────────────────────────────────────────────────────────────────┐     │
│    │                              字典表                                          │     │
│    │    ┌────────────┐    ┌────────────┐    ┌────────────┐    ┌────────────┐   │     │
│    │    │  行业字典  │    │  地区字典  │    │ 阶段字典   │    │ 用户会话   │   │     │
│    │    │Industries │    │  Regions   │    │  Stages    │    │  Sessions  │   │     │
│    │    └────────────┘    └────────────┘    └────────────┘    └────────────┘   │     │
│    └─────────────────────────────────────────────────────────────────────────────┘     │
│                                                                                         │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### 1.2 实体关系详细图

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                    实体关系详细说明                                       │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│  ┌─────────────────┐                                                                        │
│  │     users       │                                                                        │
│  ├─────────────────┤                                                                        │
│  │ PK id           │◄──────────────────┐                                                 │
│  │    username     │                   │ 1:N                                            │
│  │    email        │                   │                                                 │
│  │    phone        │                   ▼                                                 │
│  │    password     │                   │ N:1                                             │
│  │    role         │           ┌────────┴────────┐                                       │
│  │    status       │           │   projects      │                                       │
│  │    created_at   │           ├─────────────────┤                                       │
│  └─────────────────┘           │ PK id           │                                       │
│                                │ FK user_id      │───────────────┐                        │
│                                │    project_no   │               │                        │
│  ┌─────────────────┐          │    short_name   │               │ 1:N                    │
│  │ project_tags    │          │    company_name │               ▼                       │
│  ├─────────────────┤          │ FK region_id    │       ┌──────────────┐              │
│  │ PK id           │          │ FK industry_id  │       │project_docum.│              │
│  │ FK project_id   │◄─────────│ FK stage_id     │       ├──────────────┤              │
│  │    tag_name     │  N:1     │    amount_min   │       │ PK id        │              │
│  │    tag_color    │          │    amount_max   │       │ FK project_id│◄── N:1       │
│  │    created_at   │          │    valuation    │       │    file_name │              │
│  └─────────────────┘          │    status       │       │    file_url  │              │
│                               │    is_favorited  │       │    file_type │              │
│                               │    is_deleted    │       │    file_size │              │
│                               │    created_at    │       │    created_at│              │
│                               │    updated_at    │       └──────────────┘              │
│                               └──────────────────┘                                      │
│                                      │                                                    │
│                                      │ 1:N                                                │
│                                      ▼                                                    │
│                               ┌──────────────┐                                           │
│                               │match_records │                                           │
│                               ├──────────────┤        ┌──────────────┐                  │
│  ┌─────────────────┐         │ PK id         │        │   investors  │                  │
│  │  dict_stages    │         │ FK project_id │◄──N:1──│ PK id         │                  │
│  ├─────────────────┤         │ FK investor_id │───N:1─►│ FK user_id    │◄───┐          │
│  │ PK id           │◄────────│    match_score │        │    name       │    │          │
│  │    name         │  N:1    │    match_level │        │    short_name │    │          │
│  │    sort_order   │         │    industry_pts│        │    type       │    │ N:1      │
│  └─────────────────┘         │    stage_pts   │        │    logo       │    │          │
│                              │    amount_pts   │        │    founded_year   │          │
│  ┌─────────────────┐        │    history_pts │        │    scale      │    │          │
│  │dict_industries  │        │    reason      │        │    description│    │          │
│  ├─────────────────┤        │    is_viewed   │        │    is_favorited  │          │
│  │ PK id           │◄───────│    created_at  │        │    created_at │    │          │
│  │    name         │ N:1    └────────────────┘         │    updated_at │    │          │
│  │ FK parent_id    │                                      └───────┬──────┘    │          │
│  │    level       │                                              │           │          │
│  │    sort_order  │                   ┌─────────────────────────┼───────────┘           │
│  └─────────────────┘                   │                         │                        │
│                                          │ N:1                   │ N:1                     │
│  ┌─────────────────┐                   ▼                         ▼                        │
│  │ dict_regions   │            ┌─────────────────┐      ┌─────────────────┐            │
│  ├─────────────────┤            │investor_prefs   │      │    contacts     │            │
│  │ PK id           │◄──N:1─────│ PK id           │      │ PK id           │            │
│  │    name         │           │ FK investor_id  │◄─────│ FK investor_id  │            │
│  │ FK parent_id    │           │    industry_ids │      │    name         │            │
│  │    level        │           │    region_ids   │      │    position     │            │
│  │    sort_order   │           │    stage_ids    │      │    phone        │            │
│  └─────────────────┘           │    amount_min   │      │    email        │            │
│                                 │    amount_max   │      │    wechat       │            │
│                                 │    created_at   │      │    relation_lvl │            │
│                                 └─────────────────┘      │    is_primary   │            │
│                                                          │    created_at   │            │
│  ┌─────────────────┐                                   └─────────────────┘            │
│  │ user_sessions   │                                                                     │
│  ├─────────────────┤                                                                     │
│  │ PK id           │                                                                     │
│  │ FK user_id      │                                                                     │
│  │    token        │                                                                     │
│  │    ip_address   │                                                                     │
│  │    user_agent   │                                                                     │
│  │    expired_at   │                                                                     │
│  │    created_at   │                                                                     │
│  └─────────────────┘                                                                     │
│                                                                                         │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 第二部分：表结构详细设计

### 2.1 用户相关表

#### 2.1.1 用户表 (users)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| username | VARCHAR(50) | UNIQUE, NOT NULL, INDEX | 用户名 |
| password_hash | VARCHAR(255) | NOT NULL | 密码哈希 |
| email | VARCHAR(100) | UNIQUE, INDEX | 邮箱 |
| phone | VARCHAR(20) | UNIQUE, INDEX | 手机号 |
| avatar | VARCHAR(500) | NULL | 头像URL |
| role | ENUM('user','admin') | DEFAULT 'user' | 角色 |
| status | ENUM('active','inactive','deleted') | DEFAULT 'active' | 状态 |
| last_login_at | DATETIME | NULL | 最后登录时间 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP ON UPDATE | 更新时间 |

**索引**：
- PRIMARY KEY (id)
- UNIQUE (username)
- UNIQUE (email)
- UNIQUE (phone)
- INDEX (status)

---

#### 2.1.2 用户会话表 (user_sessions)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| user_id | BIGINT | FK -> users.id, NOT NULL, INDEX | 用户ID |
| token | VARCHAR(500) | UNIQUE, NOT NULL | JWT Token |
| refresh_token | VARCHAR(500) | NULL | 刷新Token |
| ip_address | VARCHAR(50) | NULL | IP地址 |
| user_agent | VARCHAR(500) | NULL | 用户代理 |
| expired_at | DATETIME | NOT NULL | 过期时间 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**：
- PRIMARY KEY (id)
- UNIQUE (token)
- INDEX (user_id)
- INDEX (expired_at)

---

### 2.2 项目相关表

#### 2.2.1 项目表 (projects)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| user_id | BIGINT | FK -> users.id, NOT NULL, INDEX | 所属用户ID |
| project_no | VARCHAR(50) | UNIQUE, NOT NULL, INDEX | 项目编号 |
| short_name | VARCHAR(50) | NOT NULL | 项目简称 |
| company_name | VARCHAR(200) | NOT NULL | 公司全称 |
| region_id | BIGINT | FK -> dict_regions.id, INDEX | 地域ID |
| industry_id | BIGINT | FK -> dict_industries.id, INDEX | 行业ID |
| stage_id | BIGINT | FK -> dict_stages.id, INDEX | 融资阶段ID |
| amount_min | DECIMAL(15,2) | NULL | 融资金额下限（万元）|
| amount_max | DECIMAL(15,2) | NULL | 融资金额上限（万元）|
| valuation | DECIMAL(15,2) | NULL | 项目估值（万元）|
| previous_amount | DECIMAL(15,2) | NULL | 上一轮融资金额 |
| previous_valuation | DECIMAL(15,2) | NULL | 上一轮项目估值 |
| invested_companies | VARCHAR(500) | NULL | 已投机构 |
| return_investment | TEXT | NULL | 返投要求 |
| historical_finance | TEXT | NULL | 历史财务数据 |
| connection_status | VARCHAR(50) | NULL | 对接状态 |
| has_fa_agreement | BOOLEAN | DEFAULT FALSE | 是否FA协议 |
| status | ENUM('potential','in_progress','paused','completed') | DEFAULT 'potential' | 项目状态 |
| remark | TEXT | NULL | 备注 |
| is_favorited | BOOLEAN | DEFAULT FALSE, INDEX | 是否收藏 |
| is_deleted | BOOLEAN | DEFAULT FALSE, INDEX | 是否删除 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP ON UPDATE | 更新时间 |

**索引**：
- PRIMARY KEY (id)
- UNIQUE (project_no)
- INDEX (user_id)
- INDEX (status)
- INDEX (industry_id)
- INDEX (region_id)
- INDEX (stage_id)
- INDEX (is_favorited)
- INDEX (is_deleted)
- INDEX (created_at DESC)

---

#### 2.2.2 项目标签表 (project_tags)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| project_id | BIGINT | FK -> projects.id, NOT NULL, INDEX | 项目ID |
| tag_name | VARCHAR(50) | NOT NULL | 标签名称 |
| tag_color | VARCHAR(20) | NULL | 标签颜色 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**：
- PRIMARY KEY (id)
- INDEX (project_id)

---

#### 2.2.3 项目文档表 (project_documents)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| project_id | BIGINT | FK -> projects.id, NOT NULL, INDEX | 项目ID |
| file_name | VARCHAR(255) | NOT NULL | 文件名称 |
| file_url | VARCHAR(500) | NOT NULL | 文件URL |
| file_type | VARCHAR(50) | NULL | 文件类型 |
| file_size | BIGINT | NULL | 文件大小（字节）|
| uploaded_by | BIGINT | FK -> users.id | 上传用户ID |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**：
- PRIMARY KEY (id)
- INDEX (project_id)

---

### 2.3 投资人相关表

#### 2.3.1 投资人表 (investors)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| user_id | BIGINT | FK -> users.id, NOT NULL, INDEX | 所属用户ID |
| name | VARCHAR(200) | NOT NULL | 机构名称 |
| short_name | VARCHAR(100) | NULL | 机构简称 |
| type | ENUM('vc','pe','angel','corporate','other') | NULL | 机构类型 |
| logo | VARCHAR(500) | NULL | Logo URL |
| founded_year | INT | NULL | 成立年份 |
| scale | VARCHAR(100) | NULL | 管理规模 |
| address | VARCHAR(300) | NULL | 总部地址 |
| description | TEXT | NULL | 机构简介 |
| is_favorited | BOOLEAN | DEFAULT FALSE, INDEX | 是否收藏 |
| is_deleted | BOOLEAN | DEFAULT FALSE, INDEX | 是否删除 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP ON UPDATE | 更新时间 |

**索引**：
- PRIMARY KEY (id)
- INDEX (user_id)
- INDEX (name)
- INDEX (type)
- INDEX (is_favorited)
- INDEX (is_deleted)

---

#### 2.3.2 投资人偏好表 (investor_preferences)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| investor_id | BIGINT | FK -> investors.id, NOT NULL, INDEX | 投资人ID |
| industry_ids | JSON | NULL | 行业偏好ID数组 |
| region_ids | JSON | NULL | 地域偏好ID数组 |
| stage_ids | JSON | NULL | 阶段偏好ID数组 |
| amount_min | DECIMAL(15,2) | NULL | 投资金额下限 |
| amount_max | DECIMAL(15,2) | NULL | 投资金额上限 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP ON UPDATE | 更新时间 |

**索引**：
- PRIMARY KEY (id)
- INDEX (investor_id)

---

#### 2.3.3 联系人表 (contacts)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| investor_id | BIGINT | FK -> investors.id, NOT NULL, INDEX | 投资人ID |
| name | VARCHAR(100) | NOT NULL | 联系人姓名 |
| position | VARCHAR(100) | NULL | 职位 |
| phone | VARCHAR(20) | NULL | 电话 |
| email | VARCHAR(100) | NULL | 邮箱 |
| wechat | VARCHAR(100) | NULL | 微信 |
| relation_level | INT | DEFAULT 3, CHECK(1-5) | 关系强度（1-5星）|
| is_primary | BOOLEAN | DEFAULT FALSE | 是否主要联系人 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | DEFAULT CURRENT_TIMESTAMP ON UPDATE | 更新时间 |

**索引**：
- PRIMARY KEY (id)
- INDEX (investor_id)

---

### 2.4 匹配相关表

#### 2.4.1 匹配记录表 (match_records)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| project_id | BIGINT | FK -> projects.id, NOT NULL, INDEX | 项目ID |
| investor_id | BIGINT | FK -> investors.id, NOT NULL, INDEX | 投资人ID |
| match_type | ENUM('project_to_investor','investor_to_project') | NOT NULL | 匹配类型 |
| match_score | INT | NOT NULL | 匹配分数（0-100）|
| match_level | ENUM('high','medium','low') | DEFAULT 'medium' | 匹配级别 |
| industry_pts | INT | DEFAULT 0 | 行业匹配得分 |
| stage_pts | INT | DEFAULT 0 | 阶段匹配得分 |
| amount_pts | INT | DEFAULT 0 | 金额匹配得分 |
| history_pts | INT | DEFAULT 0 | 历史投资得分 |
| reason | TEXT | NULL | 推荐理由 |
| is_viewed | BOOLEAN | DEFAULT FALSE | 是否已查看 |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**：
- PRIMARY KEY (id)
- UNIQUE (project_id, investor_id)
- INDEX (project_id, match_score DESC)
- INDEX (investor_id, match_score DESC)
- INDEX (created_at DESC)

---

### 2.5 字典表

#### 2.5.1 行业字典表 (dict_industries)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| name | VARCHAR(100) | NOT NULL | 行业名称 |
| parent_id | BIGINT | DEFAULT 0 | 父级ID（0表示顶级）|
| level | INT | DEFAULT 1 | 层级（1/2/3级）|
| sort_order | INT | DEFAULT 0 | 排序 |

**索引**：
- PRIMARY KEY (id)
- INDEX (parent_id)

**预置数据**：
```
1. 科技
   1.1 人工智能
   1.2 云计算
   1.3 大数据
   1.4 物联网
   1.5 软件服务
2. 医疗健康
   2.1 生物医药
   2.2 医疗器械
   2.3 医疗服务
   2.4 数字健康
3. 消费
   3.1 食品饮料
   3.2 零售
   3.3 餐饮
   3.4 服饰美妆
4. 金融
   4.1 金融科技
   4.2 保险
   4.3 银行
5. 制造业
   5.1 智能制造
   5.2 新能源
   5.3 汽车
```

---

#### 2.5.2 地区字典表 (dict_regions)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| name | VARCHAR(100) | NOT NULL | 地区名称 |
| parent_id | BIGINT | DEFAULT 0 | 父级ID |
| level | INT | DEFAULT 1 | 层级 |
| sort_order | INT | DEFAULT 0 | 排序 |

**索引**：
- PRIMARY KEY (id)
- INDEX (parent_id)

---

#### 2.5.3 融资阶段字典表 (dict_stages)

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键ID |
| name | VARCHAR(50) | NOT NULL | 阶段名称 |
| sort_order | INT | DEFAULT 0 | 排序 |

**预置数据**：
```
1. 天使轮
2. PreA
3. A轮
4. B轮
5. C轮
6. D轮及以上
7. PreIPO
```

---

## 第三部分：ER图图例

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                                    图例说明                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  实体表示：                                                                      │
│  ┌──────────────┐                                                               │
│  │   表名        │                                                               │
│  ├──────────────┤                                                               │
│  │ PK xxx       │  ← 主键 (Primary Key)                                        │
│  │ FK xxx       │  ← 外键 (Foreign Key)                                       │
│  │    xxx       │  ← 普通字段                                                   │
│  └──────────────┘                                                               │
│                                                                                 │
│  关系表示：                                                                      │
│  ─────────  一对多 (1:N)                                                        │
│  ◄───────── 多对一 (N:1)                                                        │
│  ────►      一对一 (1:1)                                                        │
│  ───◄►      多对多 (N:M)                                                        │
│                                                                                 │
│  约束说明：                                                                      │
│  NOT NULL  - 非空                                                                │
│  UNIQUE    - 唯一                                                                │
│  INDEX     - 索引                                                                │
│  DEFAULT   - 默认值                                                              │
│  CHECK     - 约束条件                                                            │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 第四部分：数据库初始化SQL

### 4.1 创建数据库

```sql
CREATE DATABASE fa_db
    WITH
    OWNER = fa_user
    ENCODING = 'UTF8'
    LC_COLLATE = 'zh_CN.utf8'
    LC_CTYPE = 'zh_CN.utf8'
    TEMPLATE = template0;

COMMENT ON DATABASE fa_db IS 'FA业务系统数据库';
```

### 4.2 创建用户表

```sql
CREATE TABLE users (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20) UNIQUE,
    avatar VARCHAR(500),
    role VARCHAR(20) DEFAULT 'user' CHECK (role IN ('user', 'admin')),
    status VARCHAR(20) DEFAULT 'active' CHECK (status IN ('active', 'inactive', 'deleted')),
    last_login_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_phone ON users(phone);
CREATE INDEX idx_users_status ON users(status);
```

### 4.3 创建字典表

```sql
-- 融资阶段字典
CREATE TABLE dict_stages (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    sort_order INT DEFAULT 0
);

INSERT INTO dict_stages (name, sort_order) VALUES
    ('天使轮', 1),
    ('PreA', 2),
    ('A轮', 3),
    ('B轮', 4),
    ('C轮', 5),
    ('D轮及以上', 6),
    ('PreIPO', 7);

-- 行业字典（示例）
CREATE TABLE dict_industries (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_id BIGINT DEFAULT 0,
    level INT DEFAULT 1,
    sort_order INT DEFAULT 0
);

-- 地区字典（示例）
CREATE TABLE dict_regions (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_id BIGINT DEFAULT 0,
    level INT DEFAULT 1,
    sort_order INT DEFAULT 0
);
```

---

## 第五部分：数据模型说明

### 5.1 数据模型特点

| 特点 | 说明 |
|------|------|
| **用户隔离** | 所有业务数据通过user_id与用户关联，实现多租户数据隔离 |
| **软删除** | 重要数据使用is_deleted字段标记删除，保护数据安全 |
| **时间戳** | 所有表包含created_at和updated_at字段，便于审计追踪 |
| **状态管理** | 使用枚举类型管理状态，确保数据一致性 |
| **JSON支持** | 偏好类字段使用JSON类型，灵活存储多值数据 |

### 5.2 关系说明

| 关系 | 说明 |
|------|------|
| 用户 → 项目 | 1:N，一个用户可创建多个项目 |
| 项目 → 标签 | 1:N，一个项目可添加多个标签 |
| 项目 → 文档 | 1:N，一个项目可上传多个文档 |
| 项目 → 匹配记录 | 1:N，一个项目可产生多条匹配记录 |
| 投资人 → 偏好 | 1:1，一个投资人对应一条偏好配置 |
| 投资人 → 联系人 | 1:N，一个投资人可添加多个联系人 |
| 投资人 → 匹配记录 | 1:N，一个投资人可产生多条匹配记录 |

---

**文档结束**
