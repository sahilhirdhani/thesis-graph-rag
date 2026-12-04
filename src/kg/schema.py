from __future__ import annotations

from enum import Enum
from typing import Literal, Optional
from pydantic import BaseModel


class PatientFactorCategory(str, Enum):
    DISEASE = "disease"
    SYMPTOM = "symptom"
    SIGN = "sign"
    LAB = "lab"
    COMORBIDITY = "comorbidity"
    DEMOGRAPHIC = "demographic"
    SETTING = "setting"


class PatientStateValue(str, Enum):
    KNOWN = "known"
    UNKNOWN = "unknown"
    CONFLICTING = "conflicting"


class EdgeType(str, Enum):
    APPLIES_TO = "APPLIES_TO"
    CONDITIONAL_ON = "CONDITIONAL_ON"
    EXCLUDES = "EXCLUDES"
    SUPPORTED_BY = "SUPPORTED_BY"
    CONTRADICTS = "CONTRADICTS"
    SUPERSEDES = "SUPERSEDES"
    DIFFERS_DUE_TO = "DIFFERS_DUE_TO"
    REQUIRES_CLARIFICATION = "REQUIRES_CLARIFICATION"
    RECOMMENDS = "RECOMMENDS"
    IS_CLASS_OF = "IS_CLASS_OF"
    INTERACTS_WITH = "INTERACTS_WITH"


class GuidelineNode(BaseModel):
    guideline_id: str
    organization: str
    title: str
    version: str
    effective_date: str
    jurisdiction: str
    care_setting: str = "General / Nephrology"
    source_file: str


class SourcePassageNode(BaseModel):
    passage_id: str
    guideline_id: str
    verbatim_text: str
    section: str = "Unknown"
    page_number: int
    source_ref: str


class RecommendationNode(BaseModel):
    rec_id: str
    guideline_id: str
    action: str
    action_type: Literal["drug", "procedure", "diagnostic", "monitoring", "referral", "lifestyle"]
    direction: Literal["recommend", "against", "conditional"]
    strength: str
    target_population: str
    passage_id: str


class ConditionNode(BaseModel):
    cond_id: str
    role: Literal["inclusion", "exclusion", "context"]
    attribute: str
    operator: Literal["==", "!=", ">", ">=", "<", "<=", "in"]
    value: str
    unit: Optional[str] = None
    logic_group: Literal["AND", "OR"] = "AND"
    passage_id: str


class PatientFactorNode(BaseModel):
    factor_id: str
    canonical_name: str
    category: PatientFactorCategory
    value_type: Literal["boolean", "numeric", "categorical"]
    unit: Optional[str] = None
    umls_cui: Optional[str] = None
    state: PatientStateValue = PatientStateValue.UNKNOWN


class EvidenceNode(BaseModel):
    evidence_id: str
    certainty: Literal["High", "Moderate", "Low", "Very Low", "Ungraded"]
    outcomes: str = ""
    benefit_risk_summary: str = ""
    passage_id: str


class InterventionNode(BaseModel):
    intervention_id: str
    canonical_name: str
    drug_class: Optional[str] = None
    action_type: Literal["drug", "procedure", "diagnostic", "monitoring", "referral", "lifestyle"]
    rxnorm_cui: Optional[str] = None


GUIDELINE_CATALOG: list[GuidelineNode] = [
    GuidelineNode(
        guideline_id="KDIGO_2024",
        organization="KDIGO",
        title="KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease",
        version="2024",
        effective_date="2024-04",
        jurisdiction="International",
        source_file="KDIGO-2024-CKD-Guideline.pdf",
    ),
    GuidelineNode(
        guideline_id="NICE_NG203",
        organization="NICE",
        title="Chronic kidney disease: assessment and management (NG203)",
        version="NG203",
        effective_date="2021-08",
        jurisdiction="UK",
        source_file="chronic-kidney-disease-assessment-and-management-pdf-66143713055173.pdf",
    ),
    GuidelineNode(
        guideline_id="ADA_2025",
        organization="ADA",
        title="11. Chronic Kidney Disease and Risk Management: Standards of Care in Diabetes—2025",
        version="2025",
        effective_date="2025-01",
        jurisdiction="US",
        source_file="ADA-2025-—-Section 11--Chronic-Kidney-Disease-and-Risk-Management-dc25S011.pdf",
    ),
    GuidelineNode(
        guideline_id="ADA_2024",
        organization="ADA",
        title="11. Chronic Kidney Disease and Risk Management: Standards of Care in Diabetes—2024",
        version="2024",
        effective_date="2024-01",
        jurisdiction="US",
        source_file="ADA-2024-—-Section-11--Chronic-Kidney-Disease-and-Risk-Management-dc24S011.pdf",
    ),
    GuidelineNode(
        guideline_id="UKKA_2023",
        organization="UKKA",
        title="UK Kidney Association Clinical Practice Guideline: SGLT-2 Inhibition in Adults with Kidney Disease",
        version="2023 Update",
        effective_date="2023-10",
        jurisdiction="UK",
        source_file="UK-Kidney-Association-Clinical-Practice-12882_2023_Article_3339.pdf",
    ),
]
