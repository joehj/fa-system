# FA业务系统 - API接口文档

## 文档信息
- **版本**：V1.0
- **日期**：2026年2月21日
- **状态**：初稿

---

## 第一部分：API规范说明

### 1.1 接口基础信息

| 项目 | 说明 |
|------|------|
| 基础URL | `https://api.fa-system.com/api/v1` |
| 本地开发 | `http://localhost:8000/api/v1` |
| 认证方式 | Bearer Token (JWT) |
| 请求格式 | `application/json` |
| 响应格式 | JSON |
| 编码 | UTF-8 |

### 1.2 通用响应格式

```json
// 成功响应
{
    "code": 200,
    "message": "success",
    "data": { },
    "pagination": {
        "page": 1,
        "page_size": 20,
        "total": 100,
        "total_pages": 5
    }
}

// 列表响应（无分页）
{
    "code": 200,
    "message": "success",
    "data": [
        { },
        { }
    ]
}

// 详情响应
{
    "code": 200,
    "message": "success",
    "data": { }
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

### 1.3 HTTP状态码说明

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 204 | 删除成功（无返回内容）|
| 400 | 请求参数错误 |
| 401 | 未授权（Token无效或过期）|
| 403 | 禁止访问（权限不足）|
| 404 | 资源不存在 |
| 422 | 业务逻辑错误 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

### 1.4 分页参数说明

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码，默认1 |
| page_size | int | 否 | 每页数量，默认20，最大100 |

### 1.5 公共请求头

| 头名称 | 说明 | 示例 |
|--------|------|------|
| Authorization | Bearer Token | `Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...` |
| Content-Type | 请求内容类型 | `application/json` |
| Accept | 响应内容类型 | `application/json` |
| X-Request-ID | 请求追踪ID | `uuid-string` |

---

## 第二部分：认证模块 (Auth)

### 2.1 用户注册

```
POST /auth/register
```

**请求体**：

```json
{
    "username": "zhangsan",
    "password": "Password123",
    "email": "zhangsan@example.com",
    "phone": "13800138000"
}
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 | 校验规则 |
|------|------|------|------|----------|
| username | string | 是 | 用户名 | 3-50字符，唯一 |
| password | string | 是 | 密码 | 至少8位，含数字和字母 |
| email | 否 | 邮箱 | 邮箱格式 | |
| phone | 否 | 手机号 | 11位数字 | |

**响应 (201)**：

```json
{
    "code": 201,
    "message": "注册成功",
    "data": {
        "id": 1,
        "username": "zhangsan",
        "email": "zhangsan@example.com",
        "phone": "13800138000",
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

**错误响应 (400)**：

```json
{
    "code": 400,
    "message": "注册失败",
    "errors": [
        {
            "field": "username",
            "message": "用户名已存在"
        }
    ]
}
```

---

### 2.2 用户登录

```
POST /auth/login
```

**请求体**：

```json
{
    "account": "zhangsan",
    "password": "Password123"
}
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| account | string | 是 | 用户名/邮箱/手机号 |
| password | string | 是 | 密码 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "登录成功",
    "data": {
        "user": {
            "id": 1,
            "username": "zhangsan",
            "email": "zhangsan@example.com",
            "phone": "13800138000",
            "avatar": "https://xxx.com/avatar.jpg",
            "role": "user"
        },
        "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "expires_in": 1800
    }
}
```

---

### 2.3 刷新Token

```
POST /auth/refresh
```

**请求体**：

```json
{
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "刷新成功",
    "data": {
        "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "expires_in": 1800
    }
}
```

---

### 2.4 用户登出

```
POST /auth/logout
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "登出成功"
}
```

---

### 2.5 发送验证码

```
POST /auth/send-code
```

**请求体**：

```json
{
    "type": "register",
    "phone": "13800138000"
}
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| type | string | 是 | 验证码类型：register/login/reset_password |
| phone | string | 是 | 手机号 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "验证码已发送",
    "data": {
        "expired_at": "2026-02-21T10:05:00Z"
    }
}
```

---

### 2.6 验证码登录

```
POST /auth/login/phone
```

**请求体**：

```json
{
    "phone": "13800138000",
    "code": "123456"
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "登录成功",
    "data": {
        "user": { },
        "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "expires_in": 1800
    }
}
```

---

## 第三部分：用户模块 (Users)

### 3.1 获取当前用户信息

```
GET /users/me
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "username": "zhangsan",
        "email": "zhangsan@example.com",
        "phone": "13800138000",
        "avatar": "https://xxx.com/avatar.jpg",
        "role": "user",
        "status": "active",
        "last_login_at": "2026-02-21T10:00:00Z",
        "created_at": "2026-01-01T00:00:00Z"
    }
}
```

---

### 3.2 更新当前用户信息

```
PUT /users/me
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "username": "zhangsan_new",
    "email": "new_email@example.com",
    "avatar": "https://xxx.com/new_avatar.jpg"
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "username": "zhangsan_new",
        "email": "new_email@example.com",
        "avatar": "https://xxx.com/new_avatar.jpg"
    }
}
```

---

### 3.3 修改密码

```
PUT /users/me/password
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "old_password": "OldPassword123",
    "new_password": "NewPassword123"
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "密码修改成功"
}
```

---

### 3.4 上传头像

```
POST /users/me/avatar
```

**请求头**：需要Authorization

**请求体**：multipart/form-data

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| file | file | 是 | 图片文件 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "上传成功",
    "data": {
        "avatar": "https://xxx.com/avatars/1.jpg"
    }
}
```

---

## 第四部分：项目模块 (Projects)

### 4.1 获取项目列表

```
GET /projects
```

**请求头**：需要Authorization

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码，默认1 |
| page_size | int | 否 | 每页数量，默认20 |
| keyword | string | 否 | 关键词搜索 |
| industry_id | int | 否 | 行业ID |
| region_id | int | 否 | 地域ID |
| stage_id | int | 否 | 融资阶段ID |
| status | string | 否 | 项目状态 |
| is_favorited | bool | 否 | 是否收藏 |
| sort_by | string | 否 | 排序字段：created_at/updated_at/amount |
| sort_order | string | 否 | 排序方式：asc/desc |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "project_no": "PRJ202602210001",
            "short_name": "智云科技",
            "company_name": "智云云计算科技有限公司",
            "region": {
                "id": 1,
                "name": "北京市"
            },
            "industry": {
                "id": 5,
                "name": "云计算"
            },
            "stage": {
                "id": 3,
                "name": "A轮"
            },
            "amount_min": 800,
            "amount_max": 1200,
            "valuation": 8000,
            "status": "in_progress",
            "is_favorited": false,
            "created_at": "2026-02-21T10:00:00Z"
        }
    ],
    "pagination": {
        "page": 1,
        "page_size": 20,
        "total": 128,
        "total_pages": 7
    }
}
```

---

### 4.2 创建项目

```
POST /projects
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "short_name": "智云科技",
    "company_name": "智云云计算科技有限公司",
    "region_id": 1,
    "industry_id": 5,
    "stage_id": 3,
    "amount_min": 800,
    "amount_max": 1200,
    "valuation": 8000,
    "previous_amount": 500,
    "previous_valuation": 5000,
    "invested_companies": "红杉资本,IDG资本",
    "return_investment": "需要返投5%",
    "historical_finance": "2025年营收1000万",
    "connection_status": "已对接",
    "has_fa_agreement": true,
    "status": "in_progress",
    "remark": "项目进展顺利"
}
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| short_name | string | 是 | 项目简称，2-50字符 |
| company_name | string | 是 | 公司全称 |
| region_id | 否 | 地域ID | |
| industry_id | 否 | 行业ID | |
| stage_id | 否 | 融资阶段ID | |
| amount_min | 否 | 融资金额下限（万元）| |
| amount_max | 否 | 融资金额上限（万元）| |
| valuation | 否 | 项目估值（万元）| |
| status | string | 否 | 项目状态，默认potential |

**响应 (201)**：

```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_no": "PRJ202602210001",
        "short_name": "智云科技",
        "company_name": "智云云计算科技有限公司",
        "status": "in_progress",
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

---

### 4.3 获取项目详情

```
GET /projects/{id}
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_no": "PRJ202602210001",
        "short_name": "智云科技",
        "company_name": "智云云计算科技有限公司",
        "region": {
            "id": 1,
            "name": "北京市"
        },
        "industry": {
            "id": 5,
            "name": "云计算"
        },
        "stage": {
            "id": 3,
            "name": "A轮"
        },
        "amount_min": 800,
        "amount_max": 1200,
        "valuation": 8000,
        "previous_amount": 500,
        "previous_valuation": 5000,
        "invested_companies": "红杉资本,IDG资本",
        "return_investment": "需要返投5%",
        "historical_finance": "2025年营收1000万",
        "connection_status": "已对接",
        "has_fa_agreement": true,
        "status": "in_progress",
        "remark": "项目进展顺利",
        "is_favorited": false,
        "tags": [
            {"id": 1, "name": "AI", "color": "#2563EB"},
            {"id": 2, "name": "云计算", "color": "#10B981"}
        ],
        "documents": [
            {
                "id": 1,
                "file_name": "商业计划书.pdf",
                "file_url": "https://xxx.com/docs/1.pdf",
                "file_type": "pdf",
                "file_size": 1024000,
                "created_at": "2026-02-21T10:00:00Z"
            }
        ],
        "match_count": 15,
        "created_at": "2026-02-21T10:00:00Z",
        "updated_at": "2026-02-21T10:00:00Z"
    }
}
```

---

### 4.4 更新项目

```
PUT /projects/{id}
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "short_name": "智云科技更新",
    "amount_min": 1000,
    "amount_max": 1500,
    "status": "in_progress"
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "project_no": "PRJ202602210001",
        "short_name": "智云科技更新",
        "updated_at": "2026-02-21T11:00:00Z"
    }
}
```

---

### 4.5 删除项目

```
DELETE /projects/{id}
```

**请求头**：需要Authorization

**响应 (204)**：

```json
{
    "code": 204,
    "message": "删除成功"
}
```

---

### 4.6 收藏项目

```
POST /projects/{id}/favorite
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "收藏成功",
    "data": {
        "is_favorited": true
    }
}
```

---

### 4.7 取消收藏

```
DELETE /projects/{id}/favorite
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "取消收藏成功",
    "data": {
        "is_favorited": false
    }
}
```

---

### 4.8 上传项目文档

```
POST /projects/{id}/documents
```

**请求头**：需要Authorization

**请求体**：multipart/form-data

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| file | file | 是 | 文档文件 |

**响应 (201)**：

```json
{
    "code": 201,
    "message": "上传成功",
    "data": {
        "id": 1,
        "file_name": "商业计划书.pdf",
        "file_url": "https://xxx.com/docs/1.pdf",
        "file_type": "pdf",
        "file_size": 1024000,
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

---

### 4.9 删除项目文档

```
DELETE /projects/{id}/documents/{doc_id}
```

**请求头**：需要Authorization

**响应 (204)**：

```json
{
    "code": 204,
    "message": "删除成功"
}
```

---

### 4.10 导入项目

```
POST /projects/import
```

**请求头**：需要Authorization

**请求体**：multipart/form-data

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| file | file | 是 | Excel文件(.xlsx/.xls) |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "导入完成",
    "data": {
        "success_count": 95,
        "fail_count": 5,
        "errors": [
            {"row": 5, "message": "项目简称不能为空"},
            {"row": 10, "message": "公司名称重复"}
        ]
    }
}
```

---

### 4.11 导出项目

```
GET /projects/export
```

**请求头**：需要Authorization

**请求参数**：同项目列表

**响应**：文件下载

```
Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
Content-Disposition: attachment; filename="项目库_20260221.xlsx"
```

---

### 4.12 添加项目标签

```
POST /projects/{id}/tags
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "tag_name": "AI",
    "tag_color": "#2563EB"
}
```

**响应 (201)**：

```json
{
    "code": 201,
    "message": "标签添加成功",
    "data": {
        "id": 1,
        "tag_name": "AI",
        "tag_color": "#2563EB"
    }
}
```

---

### 4.13 删除项目标签

```
DELETE /projects/{id}/tags/{tag_id}
```

**请求头**：需要Authorization

**响应 (204)**：

```json
{
    "code": 204,
    "message": "删除成功"
}
```

---

## 第五部分：投资人模块 (Investors)

### 5.1 获取投资人列表

```
GET /investors
```

**请求头**：需要Authorization

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码 |
| page_size | int | 否 | 每页数量 |
| keyword | string | 否 | 关键词搜索 |
| type | string | 否 | 机构类型：vc/pe/angel/corporate/other |
| is_favorited | bool | 否 | 是否收藏 |
| sort_by | string | 否 | 排序字段 |
| sort_order | string | 否 | 排序方式 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "name": "红杉资本",
            "short_name": "红杉",
            "type": "vc",
            "logo": "https://xxx.com/logo.jpg",
            "preference": {
                "industries": ["科技", "医疗"],
                "stages": ["A轮", "B轮"],
                "amount_range": "1000万-1亿"
            },
            "primary_contact": {
                "name": "张经理",
                "phone": "13800138000",
                "relation_level": 4
            },
            "is_favorited": false,
            "created_at": "2026-02-21T10:00:00Z"
        }
    ],
    "pagination": { }
}
```

---

### 5.2 创建投资人

```
POST /investors
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "name": "红杉资本中国",
    "short_name": "红杉",
    "type": "vc",
    "founded_year": 2005,
    "scale": "1000亿+",
    "address": "北京市朝阳区",
    "description": "专注于科技、消费、医疗等领域的投资",
    "preference": {
        "industry_ids": [1, 2, 5],
        "region_ids": [1, 2, 3],
        "stage_ids": [3, 4, 5],
        "amount_min": 1000,
        "amount_max": 10000
    },
    "contacts": [
        {
            "name": "张经理",
            "position": "投资经理",
            "phone": "13800138000",
            "email": "zhang@sequoia.com",
            "wechat": "zhang_wx",
            "relation_level": 4,
            "is_primary": true
        }
    ]
}
```

**响应 (201)**：

```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "name": "红杉资本中国",
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

---

### 5.3 获取投资人详情

```
GET /investors/{id}
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "name": "红杉资本中国",
        "short_name": "红杉",
        "type": "vc",
        "logo": "https://xxx.com/logo.jpg",
        "founded_year": 2005,
        "scale": "1000亿+",
        "address": "北京市朝阳区",
        "description": "专注于科技、消费、医疗等领域的投资",
        "preference": {
            "industries": [
                {"id": 1, "name": "科技"},
                {"id": 2, "name": "医疗"}
            ],
            "stages": [
                {"id": 3, "name": "A轮"},
                {"id": 4, "name": "B轮"}
            ],
            "amount_min": 1000,
            "amount_max": 10000
        },
        "contacts": [
            {
                "id": 1,
                "name": "张经理",
                "position": "投资经理",
                "phone": "13800138000",
                "email": "zhang@sequoia.com",
                "wechat": "zhang_wx",
                "relation_level": 4,
                "is_primary": true
            }
        ],
        "investment_stats": {
            "total_count": 328,
            "this_year_count": 15,
            "last_invest_date": "2026-01-15",
            "activity_level": 4
        },
        "is_favorited": false,
        "match_count": 23,
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

---

### 5.4 更新投资人

```
PUT /investors/{id}
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "name": "红杉资本中国更新",
    "scale": "1200亿+"
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "name": "红杉资本中国更新"
    }
}
```

---

### 5.5 删除投资人

```
DELETE /investors/{id}
```

**请求头**：需要Authorization

**响应 (204)**：

```json
{
    "code": 204,
    "message": "删除成功"
}
```

---

### 5.6 收藏投资人

```
POST /investors/{id}/favorite
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "收藏成功",
    "data": {
        "is_favorited": true
    }
}
```

---

### 5.7 获取投资人偏好

```
GET /investors/{id}/preference
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "industry_ids": [1, 2, 5],
        "region_ids": [1, 2, 3],
        "stage_ids": [3, 4, 5],
        "amount_min": 1000,
        "amount_max": 10000
    }
}
```

---

### 5.8 更新投资人偏好

```
PUT /investors/{id}/preference
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "industry_ids": [1, 2, 3],
    "region_ids": [1, 2],
    "stage_ids": [2, 3, 4],
    "amount_min": 500,
    "amount_max": 5000
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "更新成功",
    "data": { }
}
```

---

### 5.9 添加联系人

```
POST /investors/{id}/contacts
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "name": "李总",
    "position": "合伙人",
    "phone": "13900139000",
    "email": "li@sequoia.com",
    "wechat": "li_wx",
    "relation_level": 5,
    "is_primary": false
}
```

**响应 (201)**：

```json
{
    "code": 201,
    "message": "添加成功",
    "data": {
        "id": 2,
        "name": "李总"
    }
}
```

---

### 5.10 更新联系人

```
PUT /investors/{id}/contacts/{contact_id}
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "relation_level": 5
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "更新成功"
}
```

---

### 5.11 删除联系人

```
DELETE /investors/{id}/contacts/{contact_id}
```

**请求头**：需要Authorization

**响应 (204)**：

```json
{
    "code": 204,
    "message": "删除成功"
}
```

---

## 第六部分：匹配模块 (Matches)

### 6.1 项目匹配投资人

```
POST /matches/project/{project_id}
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "weights": {
        "industry": 0.30,
        "stage": 0.25,
        "amount": 0.25,
        "history": 0.20
    }
}
```

**参数说明**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| weights | object | 否 | 匹配权重配置 |
| weights.industry | float | 否 | 行业权重，默认0.30 |
| weights.stage | float | 否 | 阶段权重，默认0.25 |
| weights.amount | float | 否 | 金额权重，默认0.25 |
| weights.history | float | 否 | 历史权重，默认0.20 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "匹配完成",
    "data": {
        "project_id": 1,
        "project_name": "智云科技",
        "total": 15,
        "time_cost": 3.2,
        "list": [
            {
                "investor_id": 1,
                "investor_name": "红杉资本",
                "investor_type": "vc",
                "match_score": 85,
                "match_level": "high",
                "industry_pts": 30,
                "stage_pts": 25,
                "amount_pts": 20,
                "history_pts": 10,
                "key_matches": ["行业匹配", "阶段匹配", "金额匹配"],
                "reason": "专注科技领域投资，与项目行业高度匹配。投资风格激进，偏好A轮项目...",
                "primary_contact": {
                    "name": "张经理",
                    "phone": "13800138000"
                }
            }
        ]
    }
}
```

---

### 6.2 投资人匹配项目

```
POST /matches/investor/{investor_id}
```

**请求头**：需要Authorization

**请求体**：

```json
{
    "weights": {
        "industry": 0.30,
        "stage": 0.25,
        "amount": 0.25,
        "history": 0.20
    }
}
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "匹配完成",
    "data": {
        "investor_id": 1,
        "investor_name": "红杉资本",
        "total": 23,
        "time_cost": 4.1,
        "list": [
            {
                "project_id": 1,
                "project_name": "智云科技",
                "match_score": 85,
                "match_level": "high",
                "industry_pts": 30,
                "stage_pts": 25,
                "amount_pts": 20,
                "history_pts": 10,
                "key_matches": ["行业匹配", "阶段匹配"],
                "reason": "项目行业与投资人偏好高度匹配..."
            }
        ]
    }
}
```

---

### 6.3 获取匹配记录列表

```
GET /matches
```

**请求头**：需要Authorization

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码 |
| page_size | int | 否 | 每页数量 |
| project_id | int | 否 | 项目ID |
| investor_id | int | 否 | 投资人ID |
| match_type | string | 否 | 匹配类型 |
| match_level | string | 否 | 匹配级别：high/medium/low |
| is_viewed | bool | 否 | 是否已查看 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "project": {
                "id": 1,
                "name": "智云科技"
            },
            "investor": {
                "id": 1,
                "name": "红杉资本"
            },
            "match_type": "project_to_investor",
            "match_score": 85,
            "match_level": "high",
            "is_viewed": true,
            "created_at": "2026-02-21T10:00:00Z"
        }
    ],
    "pagination": { }
}
```

---

### 6.4 获取匹配详情

```
GET /matches/{id}
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project": {
            "id": 1,
            "project_no": "PRJ202602210001",
            "short_name": "智云科技",
            "company_name": "智云云计算科技有限公司",
            "industry": {"id": 5, "name": "云计算"},
            "stage": {"id": 3, "name": "A轮"},
            "amount_min": 800,
            "amount_max": 1200
        },
        "investor": {
            "id": 1,
            "name": "红杉资本",
            "type": "vc",
            "preference": {
                "industries": ["科技", "医疗"],
                "stages": ["A轮", "B轮"],
                "amount_range": "1000万-1亿"
            },
            "primary_contact": {
                "name": "张经理",
                "phone": "13800138000"
            }
        },
        "match_score": 85,
        "match_level": "high",
        "dimensions": {
            "industry": {"score": 30, "match": true, "label": "行业匹配"},
            "stage": {"score": 25, "match": true, "label": "阶段匹配"},
            "amount": {"score": 20, "match": true, "label": "金额匹配"},
            "history": {"score": 10, "match": false, "label": "历史投资"}
        },
        "reason": "专注科技领域投资，与项目行业高度匹配。投资风格激进，偏好A轮项目...",
        "is_viewed": true,
        "created_at": "2026-02-21T10:00:00Z"
    }
}
```

---

### 6.5 标记已查看

```
PUT /matches/{id}/viewed
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "标记成功",
    "data": {
        "is_viewed": true
    }
}
```

---

### 6.6 获取项目匹配历史

```
GET /matches/project/{project_id}/history
```

**请求头**：需要Authorization

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "match_time": "2026-02-21T10:00:00Z",
            "match_count": 15,
            "top_investor": {
                "name": "红杉资本",
                "score": 85
            }
        }
    ]
}
```

---

## 第七部分：字典模块 (Dict)

### 7.1 获取行业列表

```
GET /dict/industries
```

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| parent_id | int | 否 | 父级ID，获取子级 |
| level | int | 否 | 层级 |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "name": "科技",
            "parent_id": 0,
            "level": 1,
            "children": [
                {
                    "id": 5,
                    "name": "云计算",
                    "parent_id": 1,
                    "level": 2
                }
            ]
        }
    ]
}
```

---

### 7.2 获取地区列表

```
GET /dict/regions
```

**请求参数**：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| parent_id | int | 否 | 父级ID |

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "name": "北京市",
            "parent_id": 0,
            "level": 1,
            "children": [
                {
                    "id": 101,
                    "name": "朝阳区",
                    "parent_id": 1,
                    "level": 2
                }
            ]
        }
    ]
}
```

---

### 7.3 获取融资阶段列表

```
GET /dict/stages
```

**响应 (200)**：

```json
{
    "code": 200,
    "message": "success",
    "data": [
        {"id": 1, "name": "天使轮", "sort_order": 1},
        {"id": 2, "name": "PreA", "sort_order": 2},
        {"id": 3, "name": "A轮", "sort_order": 3},
        {"id": 4, "name": "B轮", "sort_order": 4},
        {"id": 5, "name": "C轮", "sort_order": 5},
        {"id": 6, "name": "D轮及以上", "sort_order": 6},
        {"id": 7, "name": "PreIPO", "sort_order": 7}
    ]
}
```

---

## 第八部分：错误码说明

### 8.1 通用错误码

| 错误码 | 说明 |
|--------|------|
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 权限不足 |
| 404 | 资源不存在 |
| 422 | 业务逻辑错误 |
| 429 | 请求过于频繁 |
| 500 | 服务器内部错误 |

### 8.2 业务错误码

| 错误码 | 说明 |
|--------|------|
| 1001 | 用户名已存在 |
| 1002 | 邮箱已注册 |
| 1003 | 手机号已注册 |
| 1004 | 用户名或密码错误 |
| 1005 | 验证码错误 |
| 1006 | 验证码已过期 |
| 1007 | Token已过期 |
| 1008 | Token无效 |
| 2001 | 项目不存在 |
| 2002 | 项目编号已存在 |
| 3001 | 投资人不存在 |
| 3002 | 投资人名称已存在 |
| 4001 | 匹配记录不存在 |
| 5001 | 文件格式不支持 |
| 5002 | 文件大小超限 |

---

**文档结束**
