"""
AI-Driven API Test Generator — Pseudocode (HW06 Agent Skill)
Author: Phuc (23120328)
Target SUT: EShop (api_specification.md + README.md)
Assigned Endpoints:
  1. GET /api/products/:id (FR-06)
  2. POST /api/checkout (FR-08)
  3. PUT /api/admin/orders/:id/status (FR-18 + FR-10 Order State Machine)
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple


@dataclass
class EndpointSpec:
    method: str
    path: str
    auth_required: bool
    required_role: Optional[str]
    path_params: List[str] = field(default_factory=list)
    body_schema: Dict[str, str] = field(default_factory=dict)
    fr_rules: List[str] = field(default_factory=list)
    sec_rules: List[str] = field(default_factory=list)
    state_oracle_endpoints: List[str] = field(default_factory=list)


@dataclass
class GeneratedTestCase:
    tc_id: str
    category: str          # EP, BVA, State, CrossAPI, Security, Schema
    title: str
    request_payload: Dict
    expected_status: int
    assertions: List[str]
    assumption_note: Optional[str] = None
    audit_label: str = "PENDING"  # VALID | INVALID | INCOMPLETE


def parse_specifications(api_spec_md: str, readme_srs_md: str) -> List[EndpointSpec]:
    """
    Step 1: Parse api_specification.md for endpoints/params/auth and cross-link
    business rules (FR-xx), FR-10 state machine, and security rules (SEC-xx).
    """
    endpoints = extract_endpoints(api_spec_md)
    srs_rules = extract_fr_and_sec_rules(readme_srs_md)

    for ep in endpoints:
        ep.fr_rules = match_functional_rules(ep, srs_rules)
        ep.sec_rules = match_security_rules(ep, srs_rules)
        ep.state_oracle_endpoints = infer_secondary_oracles(ep, endpoints)
    return endpoints


def build_ep_bva_cases(ep: EndpointSpec, llm_client) -> List[GeneratedTestCase]:
    """Step 2a: Equivalence Partitioning & Boundary Value Analysis for :id & JSON fields."""
    partitions = []
    for field_name, field_type in get_all_inputs(ep).items():
        partitions.extend(derive_valid_partitions(field_name, field_type))
        partitions.extend(derive_boundaries(field_name, field_type))     # max+1, 0, -1, 500+ chars
        partitions.extend(derive_invalid_types(field_name, field_type))  # 1.5, "abc", null, missing
    return llm_client.synthesize_cases(ep, strategy="EP_BVA", seeds=partitions)


def build_state_machine_cases(ep: EndpointSpec, llm_client) -> List[GeneratedTestCase]:
    """
    Step 2b: Build 5x5 FR-10 Order State Machine matrix (valid, skip, backward, final states,
    self-transition) and cross-API cancel checks, or emit N/A for stateless GET endpoints.
    """
    if is_stateless_readonly(ep):
        return [note_stateless_endpoint(ep)]

    states = ["pending", "confirmed", "shipping", "delivered", "canceled"]
    valid_edges: List[Tuple[str, str]] = [
        ("pending", "confirmed"),
        ("confirmed", "shipping"),
        ("shipping", "delivered"),
        ("pending", "canceled"),
        ("confirmed", "canceled"),
    ]
    matrix = build_5x5_transition_matrix(states, valid_edges, oracles=ep.state_oracle_endpoints)
    return llm_client.synthesize_cases(ep, strategy="STATE_MACHINE", seeds=matrix)


def build_security_and_schema_cases(ep: EndpointSpec, llm_client) -> List[GeneratedTestCase]:
    """
    Step 2c: Apply SEC-02 (JWT/alg:none), SEC-03 (RBAC 403), SEC-05 (SQLi/Traversal),
    and JSON Schema assertions (excluding SEC-04 UI escaping from API pass/fail).
    """
    sec_seeds = []
    if ep.auth_required:
        sec_seeds.extend(["missing_jwt_401", "invalid_jwt", "malformed_bearer", "alg_none_jwt"])
    if ep.required_role == "admin":
        sec_seeds.append("normal_user_own_order_rbac_403")
    sec_seeds.extend(["sqli_boolean", "sqli_single_quote", "sqli_stacked", "path_traversal"])

    cases = llm_client.synthesize_cases(ep, strategy="SECURITY", seeds=sec_seeds)
    cases.extend(build_json_schema_contract_cases(ep))
    return cases


def human_audit_gate(cases: List[GeneratedTestCase], reviewer) -> List[GeneratedTestCase]:
    """
    Step 3: Human-in-the-loop Audit Gate.
    Reviewer labels VALID / INVALID / INCOMPLETE, adds 'Giả định: ...' notes,
    wires secondary oracles (my-orders, cart, admin/orders), and adds missed cross-API cases.
    """
    audited = reviewer.label_and_fix(cases)
    extended = reviewer.add_missed_cross_api_and_tampering_cases(audited)
    return [c for c in audited if c.audit_label != "INVALID"] + extended


def run_generator_pipeline(api_spec_md: str, readme_srs_md: str, llm_client, reviewer):
    endpoints = parse_specifications(api_spec_md, readme_srs_md)
    final_suite = {}

    for ep in endpoints:
        raw_cases = []
        raw_cases.extend(build_ep_bva_cases(ep, llm_client))
        raw_cases.extend(build_state_machine_cases(ep, llm_client))
        raw_cases.extend(build_security_and_schema_cases(ep, llm_client))
        final_suite[ep.path] = human_audit_gate(raw_cases, reviewer)

    export_to_excel(final_suite, "HW06_TestCases_Audited_23120328.xlsx")
    export_to_postman_v21(final_suite, inject_student_id_header=True)
