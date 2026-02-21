from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import Optional, List
import json
from datetime import datetime

from app.core.database import get_db
from app.core.security import (
    verify_password, get_password_hash,
    create_access_token, create_refresh_token, decode_token
)
from app.core.config import settings
from app.models.models import (
    User, Project, ProjectTag, ProjectDocument,
    Investor, InvestorPreference, Contact, MatchRecord
)
from app.schemas.schemas import (
    UserRegister, UserLogin, TokenResponse, UserUpdate,
    ProjectCreate, ProjectUpdate, ProjectResponse,
    ProjectTagCreate, ContactCreate, ContactUpdate,
    InvestorCreate, InvestorUpdate, InvestorPreferenceCreate,
    MatchWeights, MatchResponse, MatchResultItem
)

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="无效的认证凭据")
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="无效的认证凭据")
    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    return user

# ==================== 认证模块 ====================

@router.post("/auth/register", response_model=dict)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(
        (User.username == user_data.username) |
        (User.email == user_data.email) |
        (User.phone == user_data.phone)
    ).first()
    
    if existing_user:
        if existing_user.username == user_data.username:
            raise HTTPException(status_code=400, detail="用户名已存在")
        if existing_user.email == user_data.email:
            raise HTTPException(status_code=400, detail="邮箱已注册")
        if existing_user.phone == user_data.phone:
            raise HTTPException(status_code=400, detail="手机号已注册")
    
    user = User(
        username=user_data.username,
        password_hash=get_password_hash(user_data.password),
        email=user_data.email,
        phone=user_data.phone
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    access_token = create_access_token(data={"sub": str(user.id)})
    
    return {
        "code": 201,
        "message": "注册成功",
        "data": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "phone": user.phone,
            "created_at": user.created_at.isoformat()
        }
    }

@router.post("/auth/login", response_model=dict)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        (User.username == user_data.account) |
        (User.email == user_data.account) |
        (User.phone == user_data.account)
    ).first()
    
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=400, detail="用户名或密码错误")
    
    if user.status == "deleted":
        raise HTTPException(status_code=400, detail="账号已被删除")
    
    user.last_login_at = datetime.utcnow()
    db.commit()
    
    access_token = create_access_token(data={"sub": str(user.id)})
    refresh_token = create_refresh_token(data={"sub": str(user.id)})
    
    return {
        "code": 200,
        "message": "登录成功",
        "data": {
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "phone": user.phone,
                "avatar": user.avatar,
                "role": user.role
            },
            "access_token": access_token,
            "refresh_token": refresh_token,
            "expires_in": 1800
        }
    }

@router.post("/auth/logout", response_model=dict)
def logout(current_user: User = Depends(get_current_user)):
    return {"code": 200, "message": "登出成功"}

# ==================== 用户模块 ====================

@router.get("/users/me", response_model=dict)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "phone": current_user.phone,
            "avatar": current_user.avatar,
            "role": current_user.role,
            "status": current_user.status,
            "last_login_at": current_user.last_login_at.isoformat() if current_user.last_login_at else None,
            "created_at": current_user.created_at.isoformat()
        }
    }

@router.put("/users/me", response_model=dict)
def update_current_user(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user_data.username:
        existing = db.query(User).filter(User.username == user_data.username, User.id != current_user.id).first()
        if existing:
            raise HTTPException(status_code=400, detail="用户名已存在")
        current_user.username = user_data.username
    
    if user_data.email:
        existing = db.query(User).filter(User.email == user_data.email, User.id != current_user.id).first()
        if existing:
            raise HTTPException(status_code=400, detail="邮箱已注册")
        current_user.email = user_data.email
    
    if user_data.avatar:
        current_user.avatar = user_data.avatar
    
    db.commit()
    db.refresh(current_user)
    
    return {"code": 200, "message": "更新成功", "data": {"id": current_user.id}}

# ==================== 项目模块 ====================

def generate_project_no():
    return f"PRJ{datetime.now().strftime('%Y%m%d%H%M%S')}"

@router.get("/projects", response_model=dict)
def get_projects(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    industry_id: Optional[int] = None,
    region_id: Optional[int] = None,
    stage_id: Optional[int] = None,
    status: Optional[str] = None,
    is_favorited: Optional[bool] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Project).filter(Project.user_id == current_user.id, Project.is_deleted == False)
    
    if keyword:
        query = query.filter(
            (Project.short_name.contains(keyword)) |
            (Project.company_name.contains(keyword))
        )
    if industry_id:
        query = query.filter(Project.industry_id == industry_id)
    if region_id:
        query = query.filter(Project.region_id == region_id)
    if stage_id:
        query = query.filter(Project.stage_id == stage_id)
    if status:
        query = query.filter(Project.status == status)
    if is_favorited is not None:
        query = query.filter(Project.is_favorited == is_favorited)
    
    total = query.count()
    projects = query.order_by(Project.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    result = []
    for p in projects:
        result.append({
            "id": p.id,
            "project_no": p.project_no,
            "short_name": p.short_name,
            "company_name": p.company_name,
            "region_id": p.region_id,
            "industry_id": p.industry_id,
            "stage_id": p.stage_id,
            "amount_min": float(p.amount_min) if p.amount_min else None,
            "amount_max": float(p.amount_max) if p.amount_max else None,
            "valuation": float(p.valuation) if p.valuation else None,
            "status": p.status,
            "is_favorited": p.is_favorited,
            "created_at": p.created_at.isoformat()
        })
    
    return {
        "code": 200,
        "message": "success",
        "data": result,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": (total + page_size - 1) // page_size
        }
    }

@router.post("/projects", response_model=dict)
def create_project(
    project_data: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = Project(
        user_id=current_user.id,
        project_no=generate_project_no(),
        short_name=project_data.short_name,
        company_name=project_data.company_name,
        region_id=project_data.region_id,
        industry_id=project_data.industry_id,
        stage_id=project_data.stage_id,
        amount_min=project_data.amount_min,
        amount_max=project_data.amount_max,
        valuation=project_data.valuation,
        previous_amount=project_data.previous_amount,
        previous_valuation=project_data.previous_valuation,
        invested_companies=project_data.invested_companies,
        return_investment=project_data.return_investment,
        historical_finance=project_data.historical_finance,
        connection_status=project_data.connection_status,
        has_fa_agreement=project_data.has_fa_agreement,
        status=project_data.status,
        remark=project_data.remark
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    
    if project_data.tags:
        for tag in project_data.tags:
            project_tag = ProjectTag(project_id=project.id, tag_name=tag.tag_name, tag_color=tag.tag_color)
            db.add(project_tag)
        db.commit()
    
    return {
        "code": 201,
        "message": "创建成功",
        "data": {
            "id": project.id,
            "project_no": project.project_no,
            "short_name": project.short_name,
            "status": project.status,
            "created_at": project.created_at.isoformat()
        }
    }

@router.get("/projects/{project_id}", response_model=dict)
def get_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id,
        Project.is_deleted == False
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    tags = [{"id": t.id, "tag_name": t.tag_name, "tag_color": t.tag_color} for t in project.tags]
    documents = [{
        "id": d.id, "file_name": d.file_name, "file_url": d.file_url,
        "file_type": d.file_type, "file_size": d.file_size, "created_at": d.created_at.isoformat()
    } for d in project.documents]
    match_count = db.query(MatchRecord).filter(MatchRecord.project_id == project.id).count()
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": project.id,
            "project_no": project.project_no,
            "short_name": project.short_name,
            "company_name": project.company_name,
            "region_id": project.region_id,
            "industry_id": project.industry_id,
            "stage_id": project.stage_id,
            "amount_min": float(project.amount_min) if project.amount_min else None,
            "amount_max": float(project.amount_max) if project.amount_max else None,
            "valuation": float(project.valuation) if project.valuation else None,
            "previous_amount": float(project.previous_amount) if project.previous_amount else None,
            "previous_valuation": float(project.previous_valuation) if project.previous_valuation else None,
            "invested_companies": project.invested_companies,
            "return_investment": project.return_investment,
            "historical_finance": project.historical_finance,
            "connection_status": project.connection_status,
            "has_fa_agreement": project.has_fa_agreement,
            "status": project.status,
            "remark": project.remark,
            "is_favorited": project.is_favorited,
            "tags": tags,
            "documents": documents,
            "match_count": match_count,
            "created_at": project.created_at.isoformat(),
            "updated_at": project.updated_at.isoformat() if project.updated_at else None
        }
    }

@router.put("/projects/{project_id}", response_model=dict)
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id,
        Project.is_deleted == False
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    update_data = project_data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(project, key, value)
    
    db.commit()
    db.refresh(project)
    
    return {"code": 200, "message": "更新成功", "data": {"id": project.id}}

@router.delete("/projects/{project_id}", response_model=dict)
def delete_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id,
        Project.is_deleted == False
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    project.is_deleted = True
    db.commit()
    
    return {"code": 204, "message": "删除成功"}

@router.post("/projects/{project_id}/favorite", response_model=dict)
def favorite_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    project.is_favorited = True
    db.commit()
    
    return {"code": 200, "message": "收藏成功", "data": {"is_favorited": True}}

@router.delete("/projects/{project_id}/favorite", response_model=dict)
def unfavorite_project(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    project.is_favorited = False
    db.commit()
    
    return {"code": 200, "message": "取消收藏成功", "data": {"is_favorited": False}}

# ==================== 投资人模块 ====================

@router.get("/investors", response_model=dict)
def get_investors(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    investor_type: Optional[str] = None,
    is_favorited: Optional[bool] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Investor).filter(Investor.user_id == current_user.id, Investor.is_deleted == False)
    
    if keyword:
        query = query.filter(Investor.name.contains(keyword))
    if investor_type:
        query = query.filter(Investor.type == investor_type)
    if is_favorited is not None:
        query = query.filter(Investor.is_favorited == is_favorited)
    
    total = query.count()
    investors = query.order_by(Investor.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    result = []
    for inv in investors:
        pref = inv.preference
        primary_contact = None
        if inv.contacts:
            for c in inv.contacts:
                if c.is_primary or c.relation_level >= 4:
                    primary_contact = {"name": c.name, "phone": c.phone, "relation_level": c.relation_level}
                    break
            if not primary_contact:
                primary_contact = {"name": inv.contacts[0].name, "phone": inv.contacts[0].phone, "relation_level": inv.contacts[0].relation_level}
        
        result.append({
            "id": inv.id,
            "name": inv.name,
            "short_name": inv.short_name,
            "type": inv.type,
            "logo": inv.logo,
            "preference": {
                "industries": json.loads(pref.industry_ids) if pref and pref.industry_ids else [],
                "stages": json.loads(pref.stage_ids) if pref and pref.stage_ids else [],
                "amount_range": f"{pref.amount_min}-{pref.amount_max}" if pref and pref.amount_min else "不限"
            } if pref else None,
            "primary_contact": primary_contact,
            "is_favorited": inv.is_favorited,
            "created_at": inv.created_at.isoformat()
        })
    
    return {
        "code": 200,
        "message": "success",
        "data": result,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": (total + page_size - 1) // page_size
        }
    }

@router.post("/investors", response_model=dict)
def create_investor(
    investor_data: InvestorCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    investor = Investor(
        user_id=current_user.id,
        name=investor_data.name,
        short_name=investor_data.short_name,
        type=investor_data.type,
        founded_year=investor_data.founded_year,
        scale=investor_data.scale,
        address=investor_data.address,
        description=investor_data.description
    )
    db.add(investor)
    db.commit()
    db.refresh(investor)
    
    if investor_data.preference:
        pref_data = investor_data.preference
        preference = InvestorPreference(
            investor_id=investor.id,
            industry_ids=json.dumps(pref_data.industry_ids) if pref_data.industry_ids else None,
            region_ids=json.dumps(pref_data.region_ids) if pref_data.region_ids else None,
            stage_ids=json.dumps(pref_data.stage_ids) if pref_data.stage_ids else None,
            amount_min=pref_data.amount_min,
            amount_max=pref_data.amount_max
        )
        db.add(preference)
    
    if investor_data.contacts:
        for contact_data in investor_data.contacts:
            contact = Contact(investor_id=investor.id, **contact_data.dict())
            db.add(contact)
    
    db.commit()
    
    return {
        "code": 201,
        "message": "创建成功",
        "data": {
            "id": investor.id,
            "name": investor.name,
            "created_at": investor.created_at.isoformat()
        }
    }

@router.get("/investors/{investor_id}", response_model=dict)
def get_investor(
    investor_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    investor = db.query(Investor).filter(
        Investor.id == investor_id,
        Investor.user_id == current_user.id,
        Investor.is_deleted == False
    ).first()
    
    if not investor:
        raise HTTPException(status_code=404, detail="投资人不存在")
    
    pref = investor.preference
    match_count = db.query(MatchRecord).filter(MatchRecord.investor_id == investor.id).count()
    
    contacts = [{
        "id": c.id, "name": c.name, "position": c.position,
        "phone": c.phone, "email": c.email, "wechat": c.wechat,
        "relation_level": c.relation_level, "is_primary": c.is_primary
    } for c in investor.contacts]
    
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": investor.id,
            "name": investor.name,
            "short_name": investor.short_name,
            "type": investor.type,
            "logo": investor.logo,
            "founded_year": investor.founded_year,
            "scale": investor.scale,
            "address": investor.address,
            "description": investor.description,
            "preference": {
                "industry_ids": json.loads(pref.industry_ids) if pref and pref.industry_ids else [],
                "region_ids": json.loads(pref.region_ids) if pref and pref.region_ids else [],
                "stage_ids": json.loads(pref.stage_ids) if pref and pref.stage_ids else [],
                "amount_min": float(pref.amount_min) if pref and pref.amount_min else None,
                "amount_max": float(pref.amount_max) if pref and pref.amount_max else None
            } if pref else None,
            "contacts": contacts,
            "is_favorited": investor.is_favorited,
            "match_count": match_count,
            "created_at": investor.created_at.isoformat()
        }
    }

@router.put("/investors/{investor_id}", response_model=dict)
def update_investor(
    investor_id: int,
    investor_data: InvestorUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    investor = db.query(Investor).filter(
        Investor.id == investor_id,
        Investor.user_id == current_user.id,
        Investor.is_deleted == False
    ).first()
    
    if not investor:
        raise HTTPException(status_code=404, detail="投资人不存在")
    
    update_data = investor_data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(investor, key, value)
    
    db.commit()
    db.refresh(investor)
    
    return {"code": 200, "message": "更新成功", "data": {"id": investor.id}}

@router.delete("/investors/{investor_id}", response_model=dict)
def delete_investor(
    investor_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    investor = db.query(Investor).filter(
        Investor.id == investor_id,
        Investor.user_id == current_user.id,
        Investor.is_deleted == False
    ).first()
    
    if not investor:
        raise HTTPException(status_code=404, detail="投资人不存在")
    
    investor.is_deleted = True
    db.commit()
    
    return {"code": 204, "message": "删除成功"}

@router.post("/investors/{investor_id}/favorite", response_model=dict)
def favorite_investor(
    investor_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    investor = db.query(Investor).filter(
        Investor.id == investor_id,
        Investor.user_id == current_user.id
    ).first()
    
    if not investor:
        raise HTTPException(status_code=404, detail="投资人不存在")
    
    investor.is_favorited = True
    db.commit()
    
    return {"code": 200, "message": "收藏成功", "data": {"is_favorited": True}}

# ==================== 匹配模块 ====================

@router.post("/matches/project/{project_id}", response_model=dict)
def match_project_to_investor(
    project_id: int,
    weights: MatchWeights = MatchWeights(),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.user_id == current_user.id,
        Project.is_deleted == False
    ).first()
    
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    
    investors = db.query(Investor).filter(
        Investor.user_id == current_user.id,
        Investor.is_deleted == False
    ).all()
    
    import time
    start_time = time.time()
    
    results = []
    for inv in investors:
        score = 0
        key_matches = []
        
        if inv.preference:
            pref = inv.preference
            
            if project.industry_id and pref.industry_ids:
                try:
                    industry_ids = json.loads(pref.industry_ids)
                    if project.industry_id in industry_ids:
                        score += 30
                        key_matches.append("行业匹配")
                except:
                    pass
            
            if project.stage_id and pref.stage_ids:
                try:
                    stage_ids = json.loads(pref.stage_ids)
                    if project.stage_id in stage_ids:
                        score += 25
                        key_matches.append("阶段匹配")
                except:
                    pass
            
            if project.amount_min and pref.amount_min and pref.amount_max:
                if pref.amount_min <= project.amount_min <= pref.amount_max:
                    score += 20
                    key_matches.append("金额匹配")
            
            if not key_matches:
                score += 10
        
        if score >= 70:
            level = "high"
        elif score >= 40:
            level = "medium"
        else:
            level = "low"
        
        primary_contact = None
        if inv.contacts:
            for c in inv.contacts:
                if c.is_primary:
                    primary_contact = {"name": c.name, "phone": c.phone}
                    break
            if not primary_contact:
                primary_contact = {"name": inv.contacts[0].name, "phone": inv.contacts[0].phone}
        
        results.append({
            "investor_id": inv.id,
            "investor_name": inv.name,
            "investor_type": inv.type,
            "match_score": score,
            "match_level": level,
            "industry_pts": 30 if "行业匹配" in key_matches else 0,
            "stage_pts": 25 if "阶段匹配" in key_matches else 0,
            "amount_pts": 20 if "金额匹配" in key_matches else 0,
            "history_pts": 0,
            "key_matches": key_matches,
            "reason": f"与项目匹配度较高" if key_matches else "建议关注",
            "primary_contact": primary_contact
        })
    
    results.sort(key=lambda x: x["match_score"], reverse=True)
    results = results[:15]
    
    time_cost = round(time.time() - start_time, 2)
    
    match_record = MatchRecord(
        project_id=project_id,
        investor_id=results[0]["investor_id"] if results else 0,
        match_type="project_to_investor",
        match_score=results[0]["match_score"] if results else 0,
        match_level=results[0]["match_level"] if results else "low",
        reason=results[0]["reason"] if results else "无匹配"
    )
    db.add(match_record)
    db.commit()
    
    return {
        "code": 200,
        "message": "匹配完成",
        "data": {
            "project_id": project.id,
            "project_name": project.short_name,
            "total": len(results),
            "time_cost": time_cost,
            "list": results
        }
    }

@router.get("/matches", response_model=dict)
def get_matches(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    project_id: Optional[int] = None,
    investor_id: Optional[int] = None,
    match_level: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(MatchRecord).join(Project).join(Investor).filter(
        Project.user_id == current_user.id
    )
    
    if project_id:
        query = query.filter(MatchRecord.project_id == project_id)
    if investor_id:
        query = query.filter(MatchRecord.investor_id == investor_id)
    if match_level:
        query = query.filter(MatchRecord.match_level == match_level)
    
    total = query.count()
    records = query.order_by(MatchRecord.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    result = []
    for r in records:
        result.append({
            "id": r.id,
            "project": {"id": r.project.id, "name": r.project.short_name},
            "investor": {"id": r.investor.id, "name": r.investor.name},
            "match_type": r.match_type,
            "match_score": r.match_score,
            "match_level": r.match_level,
            "is_viewed": r.is_viewed,
            "created_at": r.created_at.isoformat()
        })
    
    return {
        "code": 200,
        "message": "success",
        "data": result,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": (total + page_size - 1) // page_size
        }
    }
