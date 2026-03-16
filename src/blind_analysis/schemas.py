from pydantic import BaseModel, Field
from typing import Optional, List

class BlindQualitativeExtractionSchema(BaseModel):
    """The root schema for Phase 1: Blind Extraction."""
    value_proposition: str = Field(description="Purely qualitative description of the core product/service and the problem it solves. NO NAMES.")
    revenue_engine: str = Field(description="Mechanism of value capture (subscription, transactional, etc.). NO NUMBERS.")
    cost_structure: str = Field(description="Fixed vs. variable cost dynamics and capital intensity. NO MARGINS.")
    customer_dynamics: str = Field(description="Client concentration and behavior. NO EXACT COUNTS.")
    primary_target_customers: str = Field(description="Detailed profile of the ideal customer (e.g., 'Medium-sized regional banks'). NO NAMES.")
    industry_context: str = Field(description="The specific industry and market niche (e.g., 'Video Game Developer specializing in RPGs'). DO NOT use the company name.")
    strategic_maneuvers: str = Field(description="Tactical changes management is making (e.g., 'Increasing salaries to prevent talent drain').")
    future_catalysts_detailed: str = Field(description="Long-form description of upcoming product launches, market expansions, etc.")
    distribution_supply: str = Field(description="Supply chain complexity. NO LOCATIONS.")
    competitive_positioning: str = Field(description="Competitive landscape and perceived differentiation. NO MARKET SHARE %.")
    management_outlook: str = Field(description="Forward-looking strategic initiatives. NO DATES OR TARGETS.")
    extraction_confidence: str = Field(description="Confidence level in the extraction quality (e.g., 'High', 'Medium', 'Low'). Set to 'Low' if management relies on boilerplate jargon.")
    extraction_confidence_rationale: str = Field(description="Explanation for the confidence rating, specifically identifying if the report is too vague or corporate-standard.")

class PorterFiveForces(BaseModel):
    new_entrants: str
    supplier_power: str
    buyer_power: str
    substitutes: str
    rivalry: str

class SevenPowers(BaseModel):
    scale_economies: Optional[str]
    network_economies: Optional[str]
    switching_costs: Optional[str]
    counter_positioning: Optional[str]
    cornered_resource: Optional[str]
    branding: Optional[str]
    process_power: Optional[str]

class BlindQualitativeEvaluationSchema(BaseModel):
    """The root schema for Phase 2: Blind Evaluation."""
    mechanistic_summary: str = Field(description="How the business creates and captures value.")
    primary_target_customers: str = Field(description="Detailed profile of the ideal customer (e.g., 'Medium-sized regional banks', 'High-net-worth retail investors').")
    industry_context: str = Field(description="The specific industry and market niche.")
    strategic_maneuvers: str = Field(description="Tactical changes management is making.")
    future_catalysts_detailed: str = Field(description="Long-form description of upcoming catalysts.")
    porter_analysis: PorterFiveForces
    seven_powers: SevenPowers
    moat_rating: str = Field(description="Wide, Narrow, or None.")
    capital_efficiency: str = Field(description="Assessment of marginal cost for growth.")
    primary_structural_risks: str = Field(description="The top 3 structural risks that could break the business model.")
    tactical_conflicts: str = Field(description="Internal contradictions or tensions in the model.")
    competitive_moat_sustainability: str = Field(description="Detailed analysis of why the moat will or will not last 10 years.")
    talent_and_culture_risk: str = Field(description="Analysis of 'Brain Drain' or human capital dependency.")
    micro_cap_risks: str = Field(description="Evaluation of risks specific to micro/small-cap companies: management depth, key-person risk, customer concentration, and operational fragility.")
    extraction_confidence: str = Field(description="Passed through from Phase 1 extraction.")
    extraction_confidence_rationale: str = Field(description="Passed through from Phase 1 extraction.")
    structural_tier: int = Field(description="1 (Exceptional), 2 (Defensible but Capital Intensive), 3 (Commoditized/Fragile).")
    final_verdict: str = Field(description="Crisp final decision on structural quality.")
