"""
Synthetic Corpus Generator for Insurance Regulatory Compliance Assistant.
Generates 32 distinct, rich, structured regulatory analogues and internal compliance policies.
Satisfies AC-01 (>= 30 documents) and NFR-03 (100% synthetic).
"""

import os
from pathlib import Path

DATA_RAW_DIR = Path("data/raw")

DOCUMENTS = {
    "REG_01_IRDAI_Market_Conduct_2024.md": """# IRDAI Market Conduct Regulations 2024
**Document ID:** REG-01-MCR-2024  
**Category:** Regulatory Regulation  
**Effective Date:** 2024-04-01  
**Authority:** Insurance Regulatory and Development Authority  

## Section 1: Preamble & Scope
### Clause 1.1: Objective
This regulation establishes mandatory market-conduct standards for life and non-life insurers operating in the domestic insurance jurisdiction.

### Clause 1.2: Applicability
All registered insurance companies, web aggregators, brokers, and corporate agents must adhere strictly to these rules.

## Section 2: Fair Sales Practices & Mis-selling Prohibitions
### Clause 2.1: Misleading Representations
No insurer or insurance intermediary shall make false or misleading claims regarding policy benefits, investment yields, or non-guaranteed bonuses. All promotional materials must clearly display guaranteed vs non-guaranteed returns.

### Clause 2.2: Suitability Assessment
Insurer representatives must execute a documented Financial Suitability Assessment before issuing any unit-linked or complex investment-oriented life insurance product.

## Section 3: Point-of-Sale Disclosures
### Clause 3.1: Benefit Illustration Delivery
At the point of sale, a standardized Benefit Illustration signed by the prospective policyholder must be archived in the core underwriting record.

### Clause 3.2: Key Information Document (KID)
Insurers must deliver a standardized 2-page Key Information Document summarizing exclusions, deductibles, waiting periods, and surrender charges prior to collecting the initial premium.

## Section 4: Supervisory Penalties & Market Monitoring
### Clause 4.1: Non-Compliance Fine
Violations of fair market conduct shall attract a statutory administrative penalty of up to INR 1,00,00,000 per instance or suspension of distribution licenses.
""",

    "REG_02_Grievance_Redressal_Timelines.md": """# Statutory Grievance Redressal and Resolution Timelines Regulation
**Document ID:** REG-02-GRT-2024  
**Category:** Regulatory Standard  
**Effective Date:** 2024-01-15  
**Authority:** Insurance Regulatory Authority  

## Section 1: Customer Grievance Registration
### Clause 1.1: Acknowledgment Timeline
Every insurer must acknowledge receipt of any customer grievance, whether submitted via portal, email, or physical letter, within **3 business days** of receipt, providing a unique Complaint Reference Number (CRN).

### Clause 1.2: Grievance Categorization
Complaints must be classified into Service Deficiencies, Unfair Business Practices, Claim Delays, or Policy Servicing within 24 hours of logging.

## Section 2: Escalation & Resolution Timelines
### Clause 2.1: General Grievance Resolution
The insurer must examine and convey its final decision on any non-claim grievance within a maximum period of **14 calendar days** from the date of receipt.

### Clause 2.2: Claim Dispute Resolution
Disputes concerning repudiated or delayed insurance claims must be formally resolved or referred to the Claims Review Committee within **21 calendar days**.

### Clause 2.3: Failure of Resolution & Ombudsman Referral
If a grievance remains unresolved after 30 calendar days, the insurer must notify the complainant of their statutory right to approach the Insurance Ombudsman within 1 year.

## Section 3: Grievance Officer Obligations
### Clause 3.1: Designated Grievance Officer
Every insurance branch must designate a senior officer as the Branch Grievance Redressal Officer (GRO) whose contact details are publicly visible.
""",

    "REG_03_Point_of_Sale_Disclosures.md": """# Point of Sale (POS) Mandatory Disclosure Norms
**Document ID:** REG-03-POS-2024  
**Category:** Regulatory Mandate  
**Effective Date:** 2024-03-01  
**Authority:** Insurance Supervisory Board  

## Section 1: Pre-Contractual Disclosure Obligations
### Clause 1.1: Free Look Period Disclosure
Every insurer shall inform the policyholder at the time of proposal that they have a statutory **Free Look Period of 30 calendar days** for electronic policies and **15 calendar days** for physical policies to review terms and seek a full refund minus risk premium.

### Clause 1.2: Pre-Existing Disease (PED) Waiting Period Disclosure
For health insurance policies, the exact waiting period for Pre-Existing Diseases (maximum statutory ceiling of 36 months) must be explicitly disclosed on the first page of the policy schedule in bold font.

## Section 2: Intermediary Commission Disclosure
### Clause 2.1: Commission Transparency
Upon written request by a consumer, an insurer or broker must provide a clear written disclosure of the commission percentage paid on the product.

### Clause 2.2: Premium Breakdown
The premium quotation must clearly segregate base risk premium, rider charges, and applicable goods and services taxes.
""",

    "REG_04_Solvency_Margin_Requirements.md": """# Solvency Margin and Capital Adequacy Regulations
**Document ID:** REG-04-SOLV-2024  
**Category:** Prudential Regulation  
**Effective Date:** 2024-02-01  
**Authority:** Insurance Prudential Supervisory Commission  

## Section 1: Minimum Solvency Ratio
### Clause 1.1: Statutory Solvency Ceiling
Every direct insurer must maintain a Minimum Solvency Ratio of **150% (1.50)** of the Required Solvency Margin (RSM) at all times throughout the financial year.

### Clause 1.2: Quarterly Solvency Reporting
Insurers must submit certified Available Solvency Margin (ASM) and Required Solvency Margin (RSM) calculations to the Authority within **45 calendar days** of the end of each fiscal quarter.

## Section 2: Regulatory Intervention Triggers
### Clause 2.1: Early Warning Trigger (140% - 149%)
If an insurer's solvency ratio drops below 150% but stays above 140%, the insurer must submit a Capital Restoration Plan within 30 days.

### Clause 2.2: Critical Intervention Trigger (< 130%)
If the solvency ratio falls below 130%, the Authority reserves the right to restrict new policy issuance, cap dividend payouts, and mandate capital infusion.
""",

    "REG_05_Investment_Prudential_Norms.md": """# Prudential Norms for Insurance Asset Investment
**Document ID:** REG-05-INV-2024  
**Category:** Investment Regulation  
**Effective Date:** 2024-01-01  
**Authority:** Insurance Regulatory Board  

## Section 1: Asset Allocation Mandates for Life Insurers
### Clause 1.1: Central & State Government Securities
Life insurers must invest not less than **50% of total investment assets** in Central and State Government securities or other approved sovereign bonds.

### Clause 1.2: Housing & Infrastructure Sector Allocation
A minimum of **15% of investment assets** must be allocated to infrastructure and affordable housing debt instruments with credit ratings not lower than AA.

### Clause 1.3: Equity Exposure Ceiling
Total investment in equities shall not exceed **15% of the fund value** at cost or 20% at market value for traditional life funds.

## Section 2: Single Investee Entity Limits
### Clause 2.1: Group Company Exposure Limit
Investment in debt and equity of a single corporate group shall not exceed **10% of the insurer's total investment assets**.
""",

    "REG_06_Cyber_Security_Framework.md": """# Comprehensive Cyber Security and Data Protection Framework
**Document ID:** REG-06-CYBER-2024  
**Category:** IT & Cyber Regulation  
**Effective Date:** 2024-05-01  
**Authority:** Insurance IT & Cyber Security Board  

## Section 1: Chief Information Security Officer (CISO) Mandate
### Clause 1.1: Independent CISO Appointment
Every insurer must appoint a dedicated Chief Information Security Officer (CISO) who reports directly to the Risk Committee of the Board.

## Section 2: Cyber Incident Reporting & Containment
### Clause 2.1: Regulatory Incident Notification Timeline
Any cybersecurity incident resulting in unauthorized access, ransomware deployment, or customer data breach must be reported to the Authority and CERT-In within **6 hours** of confirmation.

### Clause 2.2: Root Cause Analysis (RCA) Submission
A comprehensive Root Cause Analysis and forensic remediation report must be submitted to the Cyber Cell within **14 calendar days** of the incident.

## Section 3: Data Encryption & Access Control
### Clause 3.1: Data at Rest and in Transit
All policyholder personally identifiable information (PII) and financial transaction logs must be encrypted using AES-256 for data at rest and TLS 1.3 for data in transit.
""",

    "REG_07_Anti_Money_Laundering_CFT.md": """# Anti-Money Laundering and Countering Financing of Terrorism (AML/CFT) Norms
**Document ID:** REG-07-AML-2024  
**Category:** Financial Crime Compliance  
**Effective Date:** 2024-01-01  
**Authority:** Financial Intelligence & Insurance Regulatory Cell  

## Section 1: Customer Due Diligence (CDD) Thresholds
### Clause 1.1: Mandatory Full KYC Threshold
Full KYC documentation (Aadhaar/Passport/OVD + PAN) is mandatory for all policy contracts where annual premium exceeds **INR 50,000** or single premium exceeds **INR 1,00,000**.

### Clause 1.2: Simplified Due Diligence
For micro-insurance contracts with sum assured under INR 1,00,000, simplified KYC based on government photo identity cards is permissible.

## Section 2: Suspicious Transaction Reporting (STR)
### Clause 2.1: STR Filing Timeline
Any suspicious transaction or cash structuring pattern must be reported to the Financial Intelligence Unit (FIU-IND) within **7 working days** of internal confirmation by the Principal Officer.

### Clause 2.2: Prohibition of Tipping Off
Under no circumstances shall the customer or third party be informed that an STR has been filed or that a transaction is under investigation.
""",

    "REG_08_Health_Insurance_Portability.md": """# Health Insurance Portability and Migration Guidelines
**Document ID:** REG-08-PORT-2024  
**Category:** Health Insurance Regulation  
**Effective Date:** 2024-04-15  
**Authority:** Insurance Health Committee  

## Section 1: Portability Application Timelines
### Clause 1.1: Policyholder Portability Request Timeline
A policyholder desiring to port their retail health policy to another insurer must apply at least **45 calendar days before the renewal date** of the existing policy.

### Clause 1.2: Acquiring Insurer Processing Timeline
The acquiring insurer must retrieve claims history and make a formal underwriting decision within **15 calendar days** of receiving data from the Insurance Information Bureau (IIB).

## Section 2: Continuity of Waiting Period Benefits
### Clause 2.1: Preservation of PED Credits
The policyholder is entitled to full continuity credit for waiting periods served on pre-existing diseases and specific illnesses up to the sum insured of the previous policy.
""",

    "REG_09_Life_Insurance_Underwriting_Practices.md": """# Life Insurance Medical and Financial Underwriting Practices
**Document ID:** REG-09-UW-2024  
**Category:** Life Underwriting Regulation  
**Effective Date:** 2024-02-15  
**Authority:** Life Insurance Underwriting Council  

## Section 1: Underwriting Proposal Turnaround Time
### Clause 1.1: Decision Communication Timeline
Insurers must communicate acceptance, requirement for medicals, counter-offer, or rejection on a life insurance proposal within **15 calendar days** of receipt of completed proposal form.

### Clause 1.2: Tele-Underwriting and Video MER
Video Medical Examination Reports (vMER) and digital consent are legally valid for sum assured up to **INR 2,00,00,000** subject to biometric identity verification.

## Section 2: Non-Medical Underwriting Limits
### Clause 2.1: Age and Sum Assured Caps
Non-medical underwriting based strictly on financial scoring is capped at age 45 and sum assured of **INR 50,00,000** for salaried individuals.
""",

    "REG_10_Motor_Third_Party_Claims_Settlement.md": """# Motor Third Party Liability Claims and Settlement Procedures
**Document ID:** REG-10-MTR-2024  
**Category:** Motor Insurance Regulation  
**Effective Date:** 2024-03-10  
**Authority:** Motor Insurance Claims Tribunal & Regulatory Authority  

## Section 1: Claims Settlement Timelines
### Clause 1.1: Surveyor Deputation Timeline
In all motor accident claims exceeding INR 50,000 estimated loss, an independent licensed surveyor must be deputed within **24 hours** in urban areas and **48 hours** in rural areas.

### Clause 1.2: Surveyor Report Submission Timeline
The surveyor must submit the final loss assessment report to the insurer within **30 calendar days** from the date of appointment.

### Clause 1.3: Claim Payment Discharge Timeline
Upon receipt of all complete claim documents and surveyor report, the insurer must settle the claim or offer settlement within **30 calendar days**.
""",

    "REG_11_Agent_Licensing_and_Code_of_Conduct.md": """# Insurance Agent Licensing, Training and Code of Conduct
**Document ID:** REG-11-AGT-2024  
**Category:** Intermediary Regulation  
**Effective Date:** 2024-01-01  
**Authority:** Intermediaries Regulatory Cell  

## Section 1: Mandatory Training & Certification
### Clause 1.1: Pre-Licensing Training Hours
Every individual aspiring to become an insurance agent must complete **50 hours** of approved classroom or digital training and clear the standardized regulatory examination.

### Clause 1.2: Continuing Professional Education (CPE)
Agents must complete a minimum of **25 hours of refresher training** every 3 years prior to license renewal.

## Section 2: Code of Conduct & Rebating Prohibition
### Clause 2.1: Prohibition of Rebates (Section 41 Analogue)
No agent shall directly or indirectly offer any rebate of premium, advantage, or special favor as an inducement to any person to take out or renew an insurance policy.
""",

    "REG_12_Surrender_Value_and_Paid_Up_Rules.md": """# Non-Linked Life Insurance Policy Surrender Value Regulations
**Document ID:** REG-12-SURR-2024  
**Category:** Policyholder Rights  
**Effective Date:** 2024-04-01  
**Authority:** Actuarial and Policyholder Protection Board  

## Section 1: Guaranteed Surrender Value (GSV)
### Clause 1.1: Minimum Eligibility Period
A non-linked life insurance policy acquires a Guaranteed Surrender Value after full payment of premiums for at least **2 consecutive years**.

### Clause 1.2: GSV Scale Calculations
The minimum GSV for policies surrendered in year 2 shall be **30% of total premiums paid**, increasing to **50% in year 4-7**, and **90% in the last 2 policy years**, excluding rider premiums.

## Section 2: Special Surrender Value (SSV)
### Clause 2.1: Actuarial Calculation Mandate
The Special Surrender Value must be calculated based on the asset share of the policy and shall never be less than the discounted value of the paid-up sum assured.
""",

    "REG_13_Reinsurance_Retention_Limits.md": """# Reinsurance Cessions and Retention Capacity Guidelines
**Document ID:** REG-13-REIN-2024  
**Category:** Reinsurance Regulation  
**Effective Date:** 2024-01-01  
**Authority:** Reinsurance Supervisory Council  

## Section 1: Domestic Retention Mandate
### Clause 1.1: Minimum Domestic Retention
Every general insurer operating in the domestic territory must retain a minimum of **50% of the total sum at risk** within domestic balance sheets before ceding to cross-border reinsurers.

### Clause 1.2: Mandatory Cession to National Reinsurer
Insurers must cede a statutory **4% of each general insurance policy sum insured** to the designated Indian National Reinsurer (GIC Re).
""",

    "REG_14_Policyholder_Protection_Regulations.md": """# Protection of Policyholders' Interests Regulations
**Document ID:** REG-14-PROT-2024  
**Category:** Consumer Protection  
**Effective Date:** 2024-03-01  
**Authority:** Policyholders Protection Bureau  

## Section 1: Policy Issuance & Dispatch Timelines
### Clause 1.1: Policy Schedule Dispatch Timeline
The insurer must issue and dispatch the physical or digital policy bond to the policyholder within **30 calendar days** from the date of proposal acceptance.

### Clause 1.2: Premium Receipt Issuance
A valid written or electronic receipt for premium collected must be generated and sent within **3 business days** of realization of funds.
""",

    "REG_15_Whistleblower_and_Vigilance_Mechanism.md": """# Whistleblower Mechanism and Anti-Fraud Governance
**Document ID:** REG-15-WB-2024  
**Category:** Corporate Governance  
**Effective Date:** 2024-02-01  
**Authority:** Governance and Ethics Council  

## Section 1: Vigilance Mechanism Establishment
### Clause 1.1: Direct Access to Audit Committee
Every insurer must establish an independent Whistleblower Hotline providing employees and agents direct, confidential access to the Chairman of the Audit Committee.

### Clause 1.2: Retaliation Protection
Any retaliatory action or detrimental treatment against a bona fide whistleblower is strictly prohibited and subject to board disciplinary sanction.
""",

    "REG_16_Outsourcing_Risk_Management.md": """# Guidelines on Outsourcing of Activities by Insurers
**Document ID:** REG-16-OUT-2024  
**Category:** Operational Risk  
**Effective Date:** 2024-01-15  
**Authority:** Operational Risk Directorate  

## Section 1: Core Activities Prohibition
### Clause 1.1: Non-Delegable Core Activities
Insurers shall not outsource core management functions including Policy Underwriting, Claim Adjudication, Investment Decisions, and Compliance Oversight.

### Clause 1.2: Permissible Outsourced Activities
Call center support, document scanning, tele-calling for renewal reminders, and IT infrastructure maintenance may be outsourced subject to strict SLA monitoring.
""",

    "REG_17_Product_Filing_and_Use_File_Procedure.md": """# Product Filing and 'Use and File' Regulatory Procedure
**Document ID:** REG-17-PROD-2024  
**Category:** Product Regulation  
**Effective Date:** 2024-04-01  
**Authority:** Product Approval Cell  

## Section 1: Use and File Regime
### Clause 1.1: General and Health Insurance Products
Insurers meeting solvency and profitability benchmarks are permitted to launch retail health and general insurance products under the 'Use and File' procedure without prior regulatory pre-approval.

### Clause 1.2: Ex-Post Filing Requirement
Complete technical product documents, actuarial certificates, and policy wordings must be submitted to the Authority within **7 business days** of commercial product launch.
""",

    "REG_18_Senior_Citizen_Health_Protection.md": """# Special Regulatory Protections for Senior Citizen Policyholders
**Document ID:** REG-18-SNR-2024  
**Category:** Health & Vulnerable Customers  
**Effective Date:** 2024-02-01  
**Authority:** Consumer Welfare Council  

## Section 1: Dedicated Senior Citizen Services
### Clause 1.1: Dedicated Service Desks
Every insurer must establish a separate channel or priority queue for senior citizen customers (aged 60 and above) at all regional branch offices.

### Clause 1.2: Rejection of Senior Citizen Proposals
No senior citizen proposal for retail health insurance shall be rejected without the prior written review and concurrence of the Chief Medical Officer (CMO).
""",

    "REG_19_Insurance_Web_Aggregator_Norms.md": """# Insurance Web Aggregator and Digital Portal Regulations
**Document ID:** REG-19-AGG-2024  
**Category:** Digital Distribution  
**Effective Date:** 2024-03-01  
**Authority:** Digital Distribution Oversight Panel  

## Section 1: Product Comparison Integrity
### Clause 1.1: Unbiased Algorithm Mandate
Web aggregators must display product comparisons based on objective, transparent algorithmic criteria without giving undue promotional preference to sponsored insurers.

### Clause 1.2: Lead Generation Consent
Customer phone numbers and personal data shall not be shared with insurers without explicit two-factor affirmative digital consent.
""",

    "REG_20_Corporate_Governance_Guidelines.md": """# Corporate Governance Guidelines for Insurance Companies
**Document ID:** REG-20-GOV-2024  
**Category:** Board Governance  
**Effective Date:** 2024-01-01  
**Authority:** Governance and Executive Oversight Board  

## Section 1: Mandatory Board Committees
### Clause 1.1: Statutory Committees
Every insurance company board of directors must constitute: (a) Audit Committee, (b) Risk Management Committee, (c) Policyholder Protection Committee, (d) Investment Committee, and (e) Nomination and Remuneration Committee.

### Clause 1.2: Independent Director Quorum
At least one-third of the board members and a majority of the Audit Committee members must be Independent Directors.
""",

    "POL_01_Internal_Claims_TAT_Policy.md": """# Internal Operating Policy: Claims Processing and Settlement Turnaround Times
**Document ID:** POL-01-CLM-TAT-2024  
**Category:** Internal Claims Policy  
**Effective Date:** 2024-01-01  
**Owner:** Claims Operations Department  

## Section 1: Cashless Health Claims Processing
### Clause 1.1: Initial Cashless Pre-Authorization
Initial pre-authorization approval or query for cashless hospitalization must be processed within **60 minutes** of electronic receipt from network hospital.

### Clause 1.2: Final Cashless Discharge Authorization
Final discharge authorization and payment clearance must be transmitted to the hospital within **120 minutes** of hospital bill submission.

## Section 2: Reimbursement Claims Adjudication
### Clause 2.1: Document Verification Timeline
Primary document scrutiny for reimbursement claims must be completed within **5 business days** of file receipt.

### Clause 2.2: Payment Execution Timeline
Approved reimbursement claim payouts must be credited via NEFT/IMPS within **3 business days** of final claim approval.
""",

    "POL_02_Internal_Point_of_Sale_Documentation.md": """# Internal Compliance Policy: Point of Sale Documentation & Verification
**Document ID:** POL-02-POS-DOC-2024  
**Category:** Sales Compliance Policy  
**Effective Date:** 2024-02-01  
**Owner:** Sales Quality Assurance Team  

## Section 1: Mandatory Document Checklist
### Clause 1.1: Identity & Age Proof Requirements
Sales representatives must collect one officially valid document (Passport, Voter ID, Driving License, or Aadhaar Masked Copy) for policyholder age and identity verification.

### Clause 1.2: High-Sum Assured Income Proof
For life cover exceeding INR 50,00,000, the last 3 years' Income Tax Returns (ITR-V) or Form 16 are mandatory before proposal submission.
""",

    "POL_03_Internal_AML_KYC_Verification.md": """# Internal Standard Operating Procedure: Anti-Money Laundering & KYC Screening
**Document ID:** POL-03-AML-SOP-2024  
**Category:** Financial Crime Compliance  
**Effective Date:** 2024-01-15  
**Owner:** Compliance & Financial Crime Directorate  

## Section 1: PEP (Politically Exposed Person) Screening
### Clause 1.1: Mandatory PEP Screening
All policy applications where annualized premium exceeds INR 1,00,000 must undergo automated PEP and OFAC sanctions screening before policy issuance.

### Clause 1.2: Enhanced Due Diligence (EDD)
Any flagged PEP application requires written approval from the Head of Compliance and Source of Wealth verification.
""",

    "POL_04_Internal_Cyber_Incident_Escalation.md": """# Internal Operating Procedure: Cyber Incident Severity Matrix & Escalation
**Document ID:** POL-04-CYBER-ESC-2024  
**Category:** Information Security Policy  
**Effective Date:** 2024-03-01  
**Owner:** Information Security Office  

## Section 1: Severity Classification
### Clause 1.1: Critical (P1) Incident Criteria
P1 incidents include active ransomware infection, database exfiltration of customer records, or core insurance portal outage > 1 hour.

### Clause 1.2: Internal Notification SLA
For P1 incidents, the Incident Response Team (IRT) must notify the CISO and Chief Risk Officer within **15 minutes** of discovery.
""",

    "POL_05_Internal_Agent_Commission_Structure.md": """# Internal Policy: Agent and Broker Remuneration & Commission Cap
**Document ID:** POL-05-REM-CAP-2024  
**Category:** Distribution Compliance  
**Effective Date:** 2024-01-01  
**Owner:** Agency Operations & Finance  

## Section 1: First Year Commission (FYC) Limits
### Clause 1.1: Traditional Life Products
First-year commission payable to insurance agents for premium paying terms >= 12 years is capped at **35% of first-year premium**.

### Clause 1.2: General & Health Insurance Products
Commission payable on retail health insurance is capped at **15% of annual premium** and commercial property insurance is capped at **10%**.
""",

    "POL_06_Internal_Underwriting_Authority_Matrix.md": """# Internal Policy: Financial and Medical Underwriting Authority Matrix
**Document ID:** POL-06-UW-AUTH-2024  
**Category:** Underwriting Governance  
**Effective Date:** 2024-01-01  
**Owner:** Chief Underwriting Officer  

## Section 1: Sign-off Thresholds
### Clause 1.1: Branch Underwriter Limit
Branch Underwriters hold sign-off authority for standard lives up to sum assured **INR 25,00,000** without adverse medical history.

### Clause 1.2: Chief Underwriting Officer (CUO) Limit
Proposals with sum assured exceeding **INR 5,00,00,000** or with loading > 150% require personal sign-off from the CUO.
""",

    "POL_07_Internal_Grievance_Escalation_Matrix.md": """# Internal Policy: Customer Grievance Level 1 to Level 3 Escalation Matrix
**Document ID:** POL-07-GRV-MAT-2024  
**Category:** Customer Experience Policy  
**Effective Date:** 2024-02-01  
**Owner:** Grievance Redressal Committee  

## Section 1: Multi-Tier Escalation
### Clause 1.1: Level 1 Grievance Officer
Customer care desk handles Level 1 issues with target resolution within **3 business days**.

### Clause 1.2: Level 2 Principal Grievance Officer
Unresolved complaints escalate to the Principal Grievance Officer at Head Office for resolution within **7 calendar days**.

### Clause 1.3: Level 3 Executive Ombudsman Committee
Critical complaints involving claim repudiation escalate to the Executive Committee within **14 calendar days**.
""",

    "POL_08_Internal_Record_Retention_and_Archival.md": """# Internal Policy: Document and Electronic Record Retention Schedule
**Document ID:** POL-08-REC-RET-2024  
**Category:** Compliance & Legal Archival  
**Effective Date:** 2024-01-01  
**Owner:** Legal and Archival Cell  

## Section 1: Mandatory Retention Schedules
### Clause 1.1: Active Policy Records
All proposal forms, medical test records, and endorsement logs must be retained for the entire policy duration plus **8 years after policy maturity or termination**.

### Clause 1.2: Claim Dossier Retention
Claim settlement files and dispute transcripts must be preserved for **10 years from the date of final claim settlement or repudiation**.
""",

    "POL_09_Internal_Fair_Treatment_of_Vulnerable_Customers.md": """# Internal Policy: Fair Treatment and Protection of Vulnerable Customers
**Document ID:** POL-09-VUL-CUST-2024  
**Category:** Customer Protection & Ethics  
**Effective Date:** 2024-03-15  
**Owner:** Ethics and Consumer Conduct Board  

## Section 1: Vulnerability Identification
### Clause 1.1: Vulnerable Customer Definition
Customers with severe cognitive impairments, visual or hearing disabilities, or individuals aged 75+ are classified as Vulnerable Customers.

### Clause 1.2: Dual Confirmation on Sales
For all sales to vulnerable customers, an independent outbound welcome call (OBW) must confirm understanding before policy issuance.
""",

    "POL_10_Internal_Third_Party_Vendor_Audit.md": """# Internal Policy: Third-Party Administrator (TPA) and Vendor Audit Protocols
**Document ID:** POL-10-TPA-AUD-2024  
**Category:** Vendor Governance  
**Effective Date:** 2024-02-01  
**Owner:** Vendor Risk Management Cell  

## Section 1: Annual Audit Requirements
### Clause 1.1: Mandatory TPA Audit Frequency
All empaneled Third Party Administrators (TPAs) must undergo an annual comprehensive compliance and IT security audit by an empaneled external auditor.

### Clause 1.2: SLA Failure Penalties
If a TPA breaches cashless claim settlement SLAs in more than 5% of monthly cases, a penalty of 10% of monthly administrative fees is levied.
""",

    "POL_11_Internal_Data_Privacy_and_GDPR_Compliance.md": """# Internal Policy: Health Data Privacy and Cross-Border Transfer Norms
**Document ID:** POL-11-PRIV-DATA-2024  
**Category:** Data Privacy & Security  
**Effective Date:** 2024-04-01  
**Owner:** Data Protection Officer (DPO)  

## Section 1: Health Record Confidentiality
### Clause 1.1: Diagnostic Data Access Restrictions
Customer medical reports and diagnostic records shall be accessible solely to licensed underwriters and claims medical doctors with multi-factor authentication.

### Clause 1.2: Cross-Border Data Storage Prohibition
All core insurance policyholder database clusters and diagnostic archives must reside strictly within domestic sovereign data centers.
""",

    "POL_12_Internal_Fraud_Investigation_and_Reporting.md": """# Internal Policy: Fraud Monitoring, Red Flag Indicators and Investigation Framework
**Document ID:** POL-12-FRD-MON-2024  
**Category:** Fraud Risk Management  
**Effective Date:** 2024-01-01  
**Owner:** Fraud Investigation Unit (FIU)  

## Section 1: Early Death Claim Investigation Trigger
### Clause 1.1: Early Claim Definition & Trigger
Any death claim occurring within **2 years from policy inception or reinstatement** is classified as an Early Claim and mandates on-ground field verification.

### Clause 1.2: Investigation Completion SLA
Field investigation for early death claims must be concluded within **30 calendar days** of claim receipt.
"""
}

def generate_corpus():
    DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for filename, content in DOCUMENTS.items():
        filepath = DATA_RAW_DIR / filename
        filepath.write_text(content.strip(), encoding="utf-8")
        count += 1
    print(f"[SUCCESS] Generated {count} synthetic regulatory documents in {DATA_RAW_DIR}")

if __name__ == "__main__":
    generate_corpus()
