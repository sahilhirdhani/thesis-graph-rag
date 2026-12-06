from __future__ import annotations

from enum import Enum
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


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


class NodeLabel(str, Enum):
    GUIDELINE = "Guideline"
    SOURCE_PASSAGE = "SourcePassage"
    RECOMMENDATION = "Recommendation"
    CONDITION = "Condition"
    CONDITION_GROUP = "ConditionGroup"
    PATIENT_FACTOR = "PatientFactor"
    EVIDENCE = "Evidence"
    INTERVENTION = "Intervention"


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
    CHILD_OF = "CHILD_OF"


class SentenceType(str, Enum):
    RECOMMENDATION = "RECOMMENDATION"
    CONDITION = "CONDITION"
    POPULATION = "POPULATION"
    EXCEPTION = "EXCEPTION"
    CONTRAINDICATION = "CONTRAINDICATION"
    MONITORING = "MONITORING"
    RATIONALE = "RATIONALE"
    DEFINITION = "DEFINITION"
    EVIDENCE = "EVIDENCE"
    OTHER = "OTHER"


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
    section_id: Optional[str] = None
    section_path: list[str] = Field(default_factory=list)
    recommendation_id: Optional[str] = None
    parent_passage_id: Optional[str] = None
    passage_type: Literal[
        "RECOMMENDATION",
        "MONITORING",
        "EXCEPTION",
        "SUPPORTING_CONTEXT",
        "GENERAL",
    ] = "GENERAL"
    sentence_ids: list[str] = Field(default_factory=list)
    dependencies: list[dict[str, Any]] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class DocumentBlock(BaseModel):
    block_id: str
    guideline_id: str
    page_number: int
    block_order: int
    block_type: Literal["heading", "paragraph", "table"]
    text: str
    font_size: float = 0.0
    is_bold: bool = False
    bbox: list[float] = Field(default_factory=list)
    heading_level: Optional[int] = None
    heading_confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    heading_uncertain: bool = False
    section_id: Optional[str] = None
    section_path: list[str] = Field(default_factory=list)
    recommendation_id: Optional[str] = None


class ClassifiedSentence(BaseModel):
    sentence_id: str
    text: str
    sentence_type: SentenceType
    guideline_id: str
    section_id: Optional[str] = None
    section_path: list[str] = Field(default_factory=list)
    page_number: int
    recommendation_id: Optional[str] = None
    confidence: float = Field(default=0.9, ge=0.0, le=1.0)
    uncertain: bool = False
    block_type: Literal["heading", "paragraph", "table"] = "paragraph"


class SentenceDependency(BaseModel):
    source_sentence_id: str
    target_sentence_id: str
    relation_type: Literal[
        "QUALIFIES",
        "MONITORING_FOR",
        "EXCEPTION_TO",
        "CONTRAINDICATION_FOR",
        "RATIONALE_FOR",
        "CONTEXT_FOR",
    ]
    confidence: float = Field(default=0.85, ge=0.0, le=1.0)
    uncertain: bool = False
    evidence: str = ""


class ProvenanceMixin(BaseModel):
    passage_id: str
    sentence_ids: list[str] = Field(default_factory=list)
    page_number: int = 0
    source_ref: str = ""
    confidence: float = Field(default=0.9, ge=0.0, le=1.0)
    uncertain: bool = False


class RecommendationNode(ProvenanceMixin):
    rec_id: str
    guideline_id: str
    action: str
    action_type: Literal["drug", "procedure", "diagnostic", "monitoring", "referral", "lifestyle"]
    direction: Literal["recommend", "against", "conditional"]
    strength: str
    strength_level: Literal["strong", "conditional", "practice_point", "unknown"] = "unknown"
    target_population: str
    intervention_id: Optional[str] = None


class ConditionGroup(BaseModel):
    group_id: str
    logic_op: Literal["AND", "OR", "NOT"] = "AND"
    parent_group_id: Optional[str] = None
    description: str = ""


class ConditionNode(ProvenanceMixin):
    cond_id: str
    rec_id: str = ""
    role: Literal["inclusion", "exclusion", "context"]
    attribute: str
    operator: Literal["==", "!=", ">", ">=", "<", "<=", "in", "between"]
    value: str
    unit: Optional[str] = None
    normalized_value: Optional[str] = None
    normalized_unit: Optional[str] = None
    logic_group: Literal["AND", "OR", "NOT"] = "AND"
    group_id: Optional[str] = None
    parent_group_id: Optional[str] = None
    factor_id: Optional[str] = None
    is_definitive: bool = True


class PatientFactorNode(BaseModel):
    factor_id: str
    canonical_name: str
    category: PatientFactorCategory
    value_type: Literal["boolean", "numeric", "categorical"]
    unit: Optional[str] = None
    umls_cui: Optional[str] = None


class EvidenceNode(ProvenanceMixin):
    evidence_id: str
    certainty: Literal["High", "Moderate", "Low", "Very Low", "Ungraded"]
    outcomes: str = ""
    benefit_risk_summary: str = ""


class InterventionNode(BaseModel):
    intervention_id: str
    canonical_name: str
    drug_class: Optional[str] = None
    parent_intervention_id: Optional[str] = None
    action_type: Literal["drug", "procedure", "diagnostic", "monitoring", "referral", "lifestyle"]
    rxnorm_cui: Optional[str] = None


class GraphEdge(BaseModel):
    edge_type: EdgeType
    source_label: NodeLabel
    source_id: str
    target_label: NodeLabel
    target_id: str
    properties: dict[str, Any] = Field(default_factory=dict)


class ExtractedKnowledgeBundle(BaseModel):
    recommendations: list[RecommendationNode] = Field(default_factory=list)
    conditions: list[ConditionNode] = Field(default_factory=list)
    condition_groups: list[ConditionGroup] = Field(default_factory=list)
    patient_factors: list[PatientFactorNode] = Field(default_factory=list)
    interventions: list[InterventionNode] = Field(default_factory=list)
    evidences: list[EvidenceNode] = Field(default_factory=list)
    validated_dependencies: list[SentenceDependency] = Field(default_factory=list)
    semantic_edges: list[GraphEdge] = Field(default_factory=list)
    rejected_items: list[dict[str, Any]] = Field(default_factory=list)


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
