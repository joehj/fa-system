from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

# 认证相关
class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class UserLogin(BaseModel):
    account: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    expires_in: int = 1800
    user: Optional[dict] = None

# 用户相关
class UserBase(BaseModel):
    username: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    avatar: Optional[str] = None

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    avatar: Optional[str] = None

class PasswordChange(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=8)

# 项目相关
class ProjectTagCreate(BaseModel):
    tag_name: str
    tag_color: Optional[str] = None

class ProjectTagResponse(ProjectTagCreate):
    id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ProjectDocumentResponse(BaseModel):
    id: int
    file_name: str
    file_url: str
    file_type: Optional[str] = None
    file_size: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True

class ProjectCreate(BaseModel):
    short_name: str = Field(..., min_length=2, max_length=50)
    company_name: str = Field(..., max_length=200)
    region_id: Optional[int] = None
    industry_id: Optional[int] = None
    stage_id: Optional[int] = None
    amount_min: Optional[float] = None
    amount_max: Optional[float] = None
    valuation: Optional[float] = None
    previous_amount: Optional[float] = None
    previous_valuation: Optional[float] = None
    invested_companies: Optional[str] = None
    return_investment: Optional[str] = None
    historical_finance: Optional[str] = None
    connection_status: Optional[str] = None
    has_fa_agreement: bool = False
    status: str = "potential"
    remark: Optional[str] = None
    tags: Optional[List[ProjectTagCreate]] = None

class ProjectUpdate(BaseModel):
    short_name: Optional[str] = None
    company_name: Optional[str] = None
    region_id: Optional[int] = None
    industry_id: Optional[int] = None
    stage_id: Optional[int] = None
    amount_min: Optional[float] = None
    amount_max: Optional[float] = None
    valuation: Optional[float] = None
    previous_amount: Optional[float] = None
    previous_valuation: Optional[float] = None
    invested_companies: Optional[str] = None
    return_investment: Optional[str] = None
    historical_finance: Optional[str] = None
    connection_status: Optional[str] = None
    has_fa_agreement: Optional[bool] = None
    status: Optional[str] = None
    remark: Optional[str] = None

class ProjectResponse(BaseModel):
    id: int
    project_no: str
    short_name: str
    company_name: str
    region_id: Optional[int] = None
    industry_id: Optional[int] = None
    stage_id: Optional[int] = None
    amount_min: Optional[float] = None
    amount_max: Optional[float] = None
    valuation: Optional[float] = None
    previous_amount: Optional[float] = None
    previous_valuation: Optional[float] = None
    invested_companies: Optional[str] = None
    return_investment: Optional[str] = None
    historical_finance: Optional[str] = None
    connection_status: Optional[str] = None
    has_fa_agreement: bool
    status: str
    remark: Optional[str] = None
    is_favorited: bool
    tags: List[ProjectTagResponse] = []
    documents: List[ProjectDocumentResponse] = []
    match_count: int = 0
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# 投资人相关
class ContactCreate(BaseModel):
    name: str
    position: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    wechat: Optional[str] = None
    relation_level: int = 3
    is_primary: bool = False

class ContactUpdate(BaseModel):
    name: Optional[str] = None
    position: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    wechat: Optional[str] = None
    relation_level: Optional[int] = None
    is_primary: Optional[bool] = None

class ContactResponse(ContactCreate):
    id: int
    investor_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class InvestorPreferenceCreate(BaseModel):
    industry_ids: Optional[str] = None
    region_ids: Optional[str] = None
    stage_ids: Optional[str] = None
    amount_min: Optional[float] = None
    amount_max: Optional[float] = None

class InvestorPreferenceResponse(InvestorPreferenceCreate):
    id: int
    investor_id: int

    class Config:
        from_attributes = True

class InvestorCreate(BaseModel):
    name: str
    short_name: Optional[str] = None
    type: Optional[str] = None
    founded_year: Optional[int] = None
    scale: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    preference: Optional[InvestorPreferenceCreate] = None
    contacts: Optional[List[ContactCreate]] = None

class InvestorUpdate(BaseModel):
    name: Optional[str] = None
    short_name: Optional[str] = None
    type: Optional[str] = None
    founded_year: Optional[int] = None
    scale: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None

class InvestorResponse(BaseModel):
    id: int
    name: str
    short_name: Optional[str] = None
    type: Optional[str] = None
    logo: Optional[str] = None
    founded_year: Optional[int] = None
    scale: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    is_favorited: bool
    preference: Optional[InvestorPreferenceResponse] = None
    contacts: List[ContactResponse] = []
    match_count: int = 0
    created_at: datetime

    class Config:
        from_attributes = True

# 匹配相关
class MatchWeights(BaseModel):
    industry: float = 0.30
    stage: float = 0.25
    amount: float = 0.25
    history: float = 0.20

class MatchResultItem(BaseModel):
    investor_id: int
    investor_name: str
    investor_type: Optional[str] = None
    match_score: int
    match_level: str
    industry_pts: int = 0
    stage_pts: int = 0
    amount_pts: int = 0
    history_pts: int = 0
    key_matches: List[str] = []
    reason: Optional[str] = None
    primary_contact: Optional[dict] = None

class MatchResponse(BaseModel):
    project_id: int
    project_name: Optional[str] = None
    investor_id: Optional[int] = None
    investor_name: Optional[str] = None
    total: int = 0
    time_cost: float = 0.0
    list: List[MatchResultItem] = []

# 通用响应
class MessageResponse(BaseModel):
    code: int = 200
    message: str = "success"
    data: Optional[dict] = None

class PaginatedResponse(BaseModel):
    code: int = 200
    message: str = "success"
    data: List = []
    pagination: Optional[dict] = None
