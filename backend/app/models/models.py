from sqlalchemy import Column, BigInteger, String, Integer, DateTime, Boolean, Text, Numeric, Enum, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import enum

class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"

class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    DELETED = "deleted"

class User(Base):
    __tablename__ = "users"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, nullable=True, index=True)
    phone = Column(String(20), unique=True, nullable=True, index=True)
    avatar = Column(String(500), nullable=True)
    role = Column(String(20), default=UserRole.USER.value)
    status = Column(String(20), default=UserStatus.ACTIVE.value)
    last_login_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    projects = relationship("Project", back_populates="user")
    investors = relationship("Investor", back_populates="user")

class ProjectStatus(str, enum.Enum):
    POTENTIAL = "potential"
    IN_PROGRESS = "in_progress"
    PAUSED = "paused"
    COMPLETED = "completed"

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False, index=True)
    project_no = Column(String(50), unique=True, nullable=False, index=True)
    short_name = Column(String(50), nullable=False)
    company_name = Column(String(200), nullable=False)
    region_id = Column(BigInteger, nullable=True)
    industry_id = Column(BigInteger, nullable=True)
    stage_id = Column(BigInteger, nullable=True)
    amount_min = Column(Numeric(15, 2), nullable=True)
    amount_max = Column(Numeric(15, 2), nullable=True)
    valuation = Column(Numeric(15, 2), nullable=True)
    previous_amount = Column(Numeric(15, 2), nullable=True)
    previous_valuation = Column(Numeric(15, 2), nullable=True)
    invested_companies = Column(String(500), nullable=True)
    return_investment = Column(Text, nullable=True)
    historical_finance = Column(Text, nullable=True)
    connection_status = Column(String(50), nullable=True)
    has_fa_agreement = Column(Boolean, default=False)
    status = Column(String(20), default=ProjectStatus.POTENTIAL.value)
    remark = Column(Text, nullable=True)
    is_favorited = Column(Boolean, default=False, index=True)
    is_deleted = Column(Boolean, default=False, index=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    user = relationship("User", back_populates="projects")
    tags = relationship("ProjectTag", back_populates="project", cascade="all, delete-orphan")
    documents = relationship("ProjectDocument", back_populates="project", cascade="all, delete-orphan")
    match_records = relationship("MatchRecord", back_populates="project", cascade="all, delete-orphan")

class ProjectTag(Base):
    __tablename__ = "project_tags"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    project_id = Column(BigInteger, ForeignKey("projects.id"), nullable=False, index=True)
    tag_name = Column(String(50), nullable=False)
    tag_color = Column(String(20), nullable=True)
    created_at = Column(DateTime, default=func.now())
    
    project = relationship("Project", back_populates="tags")

class ProjectDocument(Base):
    __tablename__ = "project_documents"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    project_id = Column(BigInteger, ForeignKey("projects.id"), nullable=False, index=True)
    file_name = Column(String(255), nullable=False)
    file_url = Column(String(500), nullable=False)
    file_type = Column(String(50), nullable=True)
    file_size = Column(BigInteger, nullable=True)
    uploaded_by = Column(BigInteger, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=func.now())
    
    project = relationship("Project", back_populates="documents")

class InvestorType(str, enum.Enum):
    VC = "vc"
    PE = "pe"
    ANGEL = "angel"
    CORPORATE = "corporate"
    OTHER = "other"

class Investor(Base):
    __tablename__ = "investors"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False, index=True)
    name = Column(String(200), nullable=False)
    short_name = Column(String(100), nullable=True)
    type = Column(String(20), nullable=True)
    logo = Column(String(500), nullable=True)
    founded_year = Column(Integer, nullable=True)
    scale = Column(String(100), nullable=True)
    address = Column(String(300), nullable=True)
    description = Column(Text, nullable=True)
    is_favorited = Column(Boolean, default=False, index=True)
    is_deleted = Column(Boolean, default=False, index=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    user = relationship("User", back_populates="investors")
    preference = relationship("InvestorPreference", back_populates="investor", uselist=False, cascade="all, delete-orphan")
    contacts = relationship("Contact", back_populates="investor", cascade="all, delete-orphan")
    match_records = relationship("MatchRecord", back_populates="investor", cascade="all, delete-orphan")

class InvestorPreference(Base):
    __tablename__ = "investor_preferences"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    investor_id = Column(BigInteger, ForeignKey("investors.id"), nullable=False, index=True)
    industry_ids = Column(Text, nullable=True)
    region_ids = Column(Text, nullable=True)
    stage_ids = Column(Text, nullable=True)
    amount_min = Column(Numeric(15, 2), nullable=True)
    amount_max = Column(Numeric(15, 2), nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    investor = relationship("Investor", back_populates="preference")

class Contact(Base):
    __tablename__ = "contacts"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    investor_id = Column(BigInteger, ForeignKey("investors.id"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    position = Column(String(100), nullable=True)
    phone = Column(String(20), nullable=True)
    email = Column(String(100), nullable=True)
    wechat = Column(String(100), nullable=True)
    relation_level = Column(Integer, default=3)
    is_primary = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    investor = relationship("Investor", back_populates="contacts")

class MatchType(str, enum.Enum):
    PROJECT_TO_INVESTOR = "project_to_investor"
    INVESTOR_TO_PROJECT = "investor_to_project"

class MatchLevel(str, enum.Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class MatchRecord(Base):
    __tablename__ = "match_records"
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    project_id = Column(BigInteger, ForeignKey("projects.id"), nullable=False, index=True)
    investor_id = Column(BigInteger, ForeignKey("investors.id"), nullable=False, index=True)
    match_type = Column(String(50), nullable=False)
    match_score = Column(Integer, nullable=False)
    match_level = Column(String(20), default=MatchLevel.MEDIUM.value)
    industry_pts = Column(Integer, default=0)
    stage_pts = Column(Integer, default=0)
    amount_pts = Column(Integer, default=0)
    history_pts = Column(Integer, default=0)
    reason = Column(Text, nullable=True)
    is_viewed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    
    project = relationship("Project", back_populates="match_records")
    investor = relationship("Investor", back_populates="match_records")
