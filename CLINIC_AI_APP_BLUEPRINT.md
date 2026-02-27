# Clinic AI Reporting App Blueprint (Motion Map 360)

This blueprint turns your idea into an executable plan that a technical team (or AI coding assistant) can implement step by step.

## 1) Product Goal
Build a web app for clinic staff that:
- accepts one or many PDFs (single tests or combined reports),
- extracts all measurements from Motion Map 360 style assessments,
- generates scientific orthopedic interpretation in a patient-friendly style,
- explains potential effects on joints/cartilage,
- outputs a branded downloadable PDF report.

## 2) Scope (v1)
### Input modules
1. 4-view posture analysis
2. 2-view squat analysis
3. Neck and shoulder ROM
4. Push-up readiness analysis
5. Thoracolumbar movement analysis
6. Body composition analysis

### Output modules
1. Clinician summary (technical)
2. Patient narrative (engaging/value-focused)
3. Joint/cartilage load implications
4. Risk stratification (low/moderate/high)
5. Corrective priorities and follow-up timeline
6. Branded PDF export

## 3) Recommended Build Path
Use a custom web app (best long-term):
- Frontend: Next.js
- Backend: FastAPI (Python)
- Database: PostgreSQL
- File storage: S3-compatible bucket
- OCR/doc parsing: Azure Document Intelligence or Google Document AI
- AI reasoning/narrative: OpenAI API
- PDF generation: HTML template -> PDF (Playwright/Puppeteer or WeasyPrint)

Why: best control over quality, medical consistency, and branding.

## 4) Data Pipeline (Core Workflow)
1. **Upload**: Staff uploads one or more reports (PDF).
2. **Document classification**: Identify each page/report type.
3. **Field extraction**: Pull values (angles, asymmetry, ROM limits, scores).
4. **Normalization**: Convert extracted data into one canonical schema.
5. **Clinical rules engine**: Apply deterministic orthopedic logic.
6. **AI narrative generation**: Convert structured findings into readable report text.
7. **Clinician review step**: doctor edits/approves final report.
8. **Branded PDF output**: final report with logo/colors/signature block.
9. **Archive**: save report version for audit/comparison over time.

## 5) Safety Model (Important)
Use a hybrid model:
- **Rules engine for clinical claims** (thresholds, classification, red flags).
- **LLM for wording only** (clarity, tone, readability).

Do not allow free-form medical diagnosis generation without constrained logic.

## 6) Database Design (Minimum)
Create tables/collections for:
- `users` (roles: surgeon, clinician, staff)
- `patients`
- `visits`
- `uploaded_files`
- `parsed_measurements`
- `inference_results`
- `generated_reports`
- `report_versions`
- `audit_logs`

## 7) Reporting Structure Template
1. Report header (clinic branding + patient + date)
2. Executive summary (plain language)
3. Assessment findings by module
4. Biomechanical interpretation
5. Joint/cartilage implications
6. Priority correction plan (short/medium/long term)
7. Recommended follow-up and re-testing period
8. Disclaimer + clinician sign-off

## 8) Prompting Framework (for AI report writing)
### System rules
- Never invent measurements.
- Use only provided extracted metrics and rule outputs.
- Keep tone scientific but understandable.
- Separate observation vs interpretation vs recommendation.

### Input payload for report generation
- Patient profile (age, sex, clinical context)
- Structured findings JSON
- Rule engine outputs
- Clinic tone/profile settings

### Output schema
- `executive_summary`
- `technical_findings`
- `cartilage_joint_impact`
- `risk_level`
- `care_plan`
- `follow_up`

## 9) 12-Week Delivery Plan
### Phase 1 (Week 1-2): Foundation
- Define data schema
- Build auth/roles
- Build patient + visit creation
- Build upload API/UI

### Phase 2 (Week 3-4): Document understanding
- PDF ingestion and classification
- Extraction for each module type
- Validation UI to correct OCR errors

### Phase 3 (Week 5-6): Clinical intelligence
- Implement deterministic rules engine
- Map findings to risk bands
- Build joint/cartilage implication library

### Phase 4 (Week 7-8): Report generation
- Add AI narrative generator with guardrails
- Build editable draft report screen
- Add clinician approval flow

### Phase 5 (Week 9-10): PDF and branding
- Branded templates
- Download/share report
- Multi-version report history

### Phase 6 (Week 11-12): Hardening
- QA with real historical reports
- Performance/security improvements
- Final pilot in clinic

## 10) Team You Need (Lean)
- 1 full-stack engineer
- 1 AI/ML engineer (part-time)
- 1 clinical reviewer (you)
- 1 UX designer (part-time)

## 11) Compliance & Risk Checklist
- Consent workflow before AI report generation
- Data encryption at rest + in transit
- Role-based permissions
- Audit logging of report edits
- Local legal/regulatory review for medical software use
- Clear disclaimer: support tool, not standalone diagnosis

## 12) MVP Success Criteria
- Staff can upload mixed PDFs in <2 minutes per patient.
- Extraction accuracy >95% after manual validation.
- Draft report generation <45 seconds.
- Surgeon edit time reduced by >50%.
- Patients report higher perceived value of consultation.

## 13) Immediate Next 7 Actions (Start Now)
1. Approve stack (Next.js + FastAPI + Postgres).
2. Collect 30 anonymized sample reports covering all modules.
3. Define exact measurement dictionary and normal ranges.
4. Draft clinic report tone guide (scientific + motivating).
5. Build wireframes: upload, review, report screens.
6. Build parser prototype for one module (4-view posture).
7. Validate with 5 real cases before scaling to all modules.

---
If you want, the next deliverable can be:
1) exact API contract,
2) database SQL schema,
3) first production prompt set,
4) branded HTML-to-PDF template starter.
