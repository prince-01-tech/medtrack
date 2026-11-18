import uuid
from datetime import datetime
from sqlalchemy import (
    Column, String, Boolean, DateTime, Integer, Float,
    ForeignKey, JSON, Text, Enum as SAEnum
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum


class UserRole(str, enum.Enum):
    patient = "patient"
    caregiver = "caregiver"
    provider = "provider"
    admin = "admin"


class DoseStatus(str, enum.Enum):
    taken = "taken"
    missed = "missed"
    skipped = "skipped"
    snoozed = "snoozed"
    upcoming = "upcoming"


class ScheduleFrequency(str, enum.Enum):
    daily = "daily"
    specific_days = "specific_days"
    every_x_hours = "every_x_hours"
    every_x_days = "every_x_days"
    cycle = "cycle"
    prn = "prn"


class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone = Column(String(20), unique=True, nullable=True)
    email = Column(String(255), unique=True, nullable=True)
    name = Column(String(255), nullable=False, default="")
    role = Column(SAEnum(UserRole), default=UserRole.patient)
    timezone = Column(String(60), default="Africa/Douala")
    wake_time = Column(String(5), default="07:00")  # HH:MM
    sleep_time = Column(String(5), default="22:00")
    fcm_token = Column(Text, nullable=True)
    is_premium = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    profiles = relationship("UserProfile", back_populates="user")
    medications = relationship("Medication", back_populates="user")


class UserProfile(Base):
    __tablename__ = "user_profiles"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    name = Column(String(255), nullable=False)
    avatar_url = Column(Text, nullable=True)
    date_of_birth = Column(DateTime, nullable=True)
    gender = Column(String(50), nullable=True)
    blood_type = Column(String(10), nullable=True)
    conditions = Column(JSON, default=list)
    allergies = Column(JSON, default=list)
    weight_kg = Column(Float, nullable=True)
    height_cm = Column(Float, nullable=True)
    is_child = Column(Boolean, default=False)

    user = relationship("User", back_populates="profiles")


class Medication(Base):
    __tablename__ = "medications"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    name = Column(String(255), nullable=False)
    generic_name = Column(String(255), nullable=True)
    form = Column(String(50), default="tablet")
    strength = Column(String(50), nullable=False)
    unit = Column(String(20), default="mg")
    color_hex = Column(String(10), default="#E8F5E9")
    shape = Column(String(50), nullable=True)
    photo_url = Column(Text, nullable=True)
    reason = Column(Text, nullable=True)
    prescriber = Column(String(255), nullable=True)
    pharmacy = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    is_sensitive = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="medications")
    schedules = relationship("MedSchedule", back_populates="medication")
    dose_logs = relationship("DoseLog", back_populates="medication")
    inventory = relationship("Inventory", back_populates="medication", uselist=False)


class MedSchedule(Base):
    __tablename__ = "med_schedules"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    medication_id = Column(UUID(as_uuid=True), ForeignKey("medications.id"), nullable=False)
    frequency = Column(SAEnum(ScheduleFrequency), default=ScheduleFrequency.daily)
    times = Column(JSON, default=list)       # ["08:00", "20:00"]
    weekdays = Column(JSON, nullable=True)   # [1,2,3,4,5] Mon-Fri
    interval_hours = Column(Integer, nullable=True)
    interval_days = Column(Integer, nullable=True)
    cycle_on_days = Column(Integer, nullable=True)
    cycle_off_days = Column(Integer, nullable=True)
    meal_anchor = Column(String(50), nullable=True)
    amount_per_dose = Column(Float, default=1.0)
    start_date = Column(DateTime, nullable=False, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)

    medication = relationship("Medication", back_populates="schedules")
    dose_logs = relationship("DoseLog", back_populates="schedule")
    reminder_configs = relationship("ReminderConfig", back_populates="schedule")


class DoseLog(Base):
    __tablename__ = "dose_logs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    medication_id = Column(UUID(as_uuid=True), ForeignKey("medications.id"), nullable=False)
    schedule_id = Column(UUID(as_uuid=True), ForeignKey("med_schedules.id"), nullable=True)
    scheduled_at = Column(DateTime, nullable=False)
    logged_at = Column(DateTime, nullable=True)
    status = Column(SAEnum(DoseStatus), default=DoseStatus.upcoming)
    amount_taken = Column(Float, nullable=True)
    skip_reason = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    medication = relationship("Medication", back_populates="dose_logs")
    schedule = relationship("MedSchedule", back_populates="dose_logs")


class ReminderConfig(Base):
    __tablename__ = "reminder_configs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    schedule_id = Column(UUID(as_uuid=True), ForeignKey("med_schedules.id"), nullable=False)
    push_enabled = Column(Boolean, default=True)
    call_enabled = Column(Boolean, default=False)
    sms_enabled = Column(Boolean, default=False)
    tts_enabled = Column(Boolean, default=True)
    offset_minutes = Column(Integer, default=0)
    escalation_config = Column(JSON, default=dict)  # {delay_min: 5, steps: ["push","call","caregiver"]}

    schedule = relationship("MedSchedule", back_populates="reminder_configs")


class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    medication_id = Column(UUID(as_uuid=True), ForeignKey("medications.id"), unique=True, nullable=False)
    current_count = Column(Float, default=0)
    low_threshold = Column(Float, default=7)
    expiry_date = Column(DateTime, nullable=True)
    cost_per_unit = Column(Float, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    medication = relationship("Medication", back_populates="inventory")


class HealthMetric(Base):
    __tablename__ = "health_metrics"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    metric_type = Column(String(50), nullable=False)  # bp, glucose, weight, mood, etc.
    value = Column(Float, nullable=False)
    value2 = Column(Float, nullable=True)             # for BP: diastolic
    unit = Column(String(20), nullable=True)
    context = Column(String(100), nullable=True)      # before_meal, after_exercise
    notes = Column(Text, nullable=True)
    logged_at = Column(DateTime, default=datetime.utcnow)


class CaregiverLink(Base):
    __tablename__ = "caregiver_links"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    caregiver_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    can_view = Column(Boolean, default=True)
    can_edit = Column(Boolean, default=False)
    can_receive_alerts = Column(Boolean, default=True)
    alert_delay_minutes = Column(Integer, default=30)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    actor_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    action = Column(String(100), nullable=False)
    target_type = Column(String(50), nullable=True)
    target_id = Column(String(100), nullable=True)
    extra_data = Column("metadata", JSON, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow)

