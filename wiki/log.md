# Log

Append-only. Newest entry at the bottom. One entry per ingest / lint /
major edit. See `CLAUDE.md` §6 for the format contract.

## 2026-08-25 — Wiki initialized; first ingest (the LLM Wiki pattern itself)
- Source: sources/2026-08-25-llm-wiki-pattern.md (Karpathy's LLM Wiki gist)
- Created: [[LLM Wiki Pattern]], [[This Repository]]
- Updated: wiki/index.md (added Meta section)
- Notes: Bootstrapped the schema (`CLAUDE.md`), folder conventions
  (`sources/`, `wiki/topics/`), and ran the first ingest against the
  pattern's own source document as a worked example. No contradictions
  found (empty wiki).

## 2026-10-06 — Ingested Epic Training Quick Start Guide template (.dotx)
- Source: sources/2026-10-06-epic-training-quick-start-guide-template.md (extraction) and sources/2026-10-06-epic-training-quick-start-guide-template.dotx (original binary)
- Created: [[Epic Training Quick Start Guide Template]]
- Updated: wiki/index.md (new "Documents and templates" area)
- Notes: Extracted from the template XML: page setup, fonts, brand colors, header, footer gradient, callout box construction. No contradictions found (no related pages existed).

## 2026-10-06 — Converted first guide; recorded conversion rules; corrected body font
- Source: sources/2026-10-06-amb-clinician-rooming-a-patient-nurse-v3-old.pdf (Outpatient Clinician Rooming a Patient, v.3 02.01.2021)
- Created: [[Quick Start Guide Conversion Rules]]
- Updated: [[Epic Training Quick Start Guide Template]] (body font corrected from Calibri Light to Calibri 11 pt; link to conversion rules), wiki/index.md
- Notes: The earlier body-font claim was wrong. Added tools/build_guide.py so the build can be repeated in a fresh session. Built guide delivered as a .docx in chat, not stored in the repo. Old PDF footer said "UW Medicine | SCCA"; template says "Fred Hutch" and was kept.

## 2026-10-12 — Marked every "Epic" in the first guide with a purple placeholder
- Updated: [[Quick Start Guide Conversion Rules]]; deliverables/Epic_Training_Quick_Start_Guide_Outpatient_Clinician_Rooming_a_Patient.docx
- Notes: Two occurrences found (header "Epic Training" and one callout box). Both now read "[Epic]" with purple shading. The header change departs from the template's fixed header text; revert by removing the brackets and shading.

## 2026-10-12 — Removed the word "Epic" from the first guide
- Updated: [[Quick Start Guide Conversion Rules]]; deliverables/Epic_Training_Quick_Start_Guide_Outpatient_Clinician_Rooming_a_Patient.docx
- Notes: Supersedes the earlier "[Epic]" placeholder. Header and callout now hold a blank purple placeholder. Also removed the template name from document properties and two unused epic.com link relationships. The file name still contains "Epic".

## 2026-11-09 — Converted the AMB BCMA FAQ onto the template; made the builder reusable
- Source: sources/2026-11-09-amb-bcma-faq-v8-old.docx (v.8 2024.1231 EYL)
- Created: deliverables/Epic_Training_Quick_Start_Guide_AMB_BCMA_FAQ.docx, tools/run_guide.sh, tools/guides/rooming.py, tools/guides/bcma_faq.py
- Updated: [[Quick Start Guide Conversion Rules]] (FAQ rules, new build instructions, open item), tools/build_guide.py (now config-driven; adds links, standalone bullets, blank placeholder, file-internals cleanup)
- Notes: Two "Epic" mentions in answers and the header brand word are purple blanks. Judgment calls to confirm with the user: header drops "Quick Start Guide"; one Heading 2 groups the questions; "Q:"/"A:" labels dropped; "Best Practice for to document" left as written (missing word, not guessed). Rooming guide rebuilds to identical text.

## 2026-11-17 — Converted the Procedure Documentation tip sheet onto the template
- Source: sources/2026-11-17-procedure-documentation-tipsheet-old.docx (footer 05.01.2020 UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Procedure_Documentation_Tip_Sheet.docx, tools/guides/procedure_documentation.py
- Updated: [[Quick Start Guide Conversion Rules]] (tip-sheet rules), tools/build_guide.py (italic markup, extra bullet levels, purple blank inside header line 3)
- Notes: Epic appeared in header lines 1 and 3 only; both are purple blanks and a search of the file finds none left. Four callout boxes mapped by icon. Placement of floating screenshots was decided from what each image shows.

## 2026-11-17 — Converted the AMB MyChart Practice (PRA) Environment tip sheet onto the template
- Source: sources/2026-11-17-amb-mychart-practice-environment-tipsheet-old.pdf (footer 09/18/22 JMAMB/DAP | UW Medicine | FHCC)
- Created: deliverables/Epic_Training_Quick_Start_Guide_MyChart_PRA_Environment_Tip_Sheet.docx, tools/guides/mychart_pra.py
- Updated: [[Quick Start Guide Conversion Rules]] (tables, URLs, callout meaning rule), tools/build_guide.py (data tables, blanks inside headings and TOC, line breaks)
- Notes: Seven "Epic" mentions in text plus the header brand word are purple blanks. Two URLs that contain "epic" (host name and path) were kept so the links keep working. Data tables follow the callout style with no shading, which departs from the source's purple header; flagged to the user.

## 2026-11-30 — Converted the Speech Therapy "How to Write a Note" guide onto the template
- Source: sources/2026-11-30-amb-ancillary-how-to-create-a-note-speech-therapy-v2-old.docx (v.2 03.12.21 UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_How_to_Write_a_Note_Speech_Therapy.docx, tools/guides/speech_therapy_note.py
- Updated: [[Quick Start Guide Conversion Rules]] (concept lists, mixed table cells, literal asterisks), tools/build_guide.py (multi-paragraph table cells with bullets, \\* escape)
- Notes: Header brand word and five "Epic" mentions are purple blanks; none left in the file. Source had two Heading 1s and two Heading 2s; mapped to Heading 2 and Heading 3 under a Heading 1 from the header title. The trailing SmartText/SmartPhrase table was kept in place at the end of "Editing Your Note".

## 2026-12-01 — Converted the AMB BCMA tip sheet onto the template
- Source: sources/2026-12-01-amb-bcma-tip-sheet-v3-old.docx (v.3 2024.1231 EYL, UW Medicine | FHCC)
- Created: deliverables/Epic_Training_Quick_Start_Guide_AMB_BCMA_Tip_Sheet.docx, tools/guides/bcma_tipsheet.py
- Updated: [[Quick Start Guide Conversion Rules]] (repeat-pattern note)
- Notes: Header brand word and one step mention of "Epic" are purple blanks; none left in the file. Two "i" boxes became Efficiency Tips and the "!" box an Important Note. No builder changes were needed.

## 2026-12-02 — Converted the AMB BCMA SlicerDicer Reports tip sheet onto the template
- Source: sources/2026-12-02-amb-bcma-slicerdicer-reports-tip-sheet-v1-old.docx (v.1 2025.05.22 EYL, UW Medicine)
- Created: deliverables/Epic_Training_Quick_Start_Guide_AMB_BCMA_SlicerDicer_Reports_Tip_Sheet.docx, tools/guides/bcma_slicerdicer.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Header brand word and one step mention of "Epic" are purple blanks; none left in the file. The closing "learn more" box kept both live links. No builder changes needed.

## 2026-12-03 — Converted the Health Maintenance follow-up dates guide onto the template
- Source: sources/2026-12-03-amb-health-maintenance-follow-up-dates-v1-old.docx (v.1 09.23.2021, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Health_Maintenance_Follow_up_Dates.docx, tools/guides/health_maintenance_followup.py
- Updated: [[Quick Start Guide Conversion Rules]], tools/build_guide.py (empty paragraph between consecutive body paragraphs)
- Notes: The source had no "Epic" text; only the template header brand word is a purple blank. All seven earlier guides were rebuilt after the builder change and their text is identical to the delivered files.

## 2026-12-04 — Converted the Anti-Amyloid Checklist guide onto the template
- Source: sources/2026-12-04-amb-anti-amyloid-checklist-v1-old.docx (v1.0 11.10.2023 AMBJM, UW Medicine | Fred Hutch)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Anti_Amyloid_Checklist.docx, tools/guides/anti_amyloid_checklist.py
- Updated: [[Quick Start Guide Conversion Rules]], tools/build_guide.py (indented paragraph inside a numbered list)
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left in the file. All eight earlier guides rebuild to text identical to their delivered files. Judgment calls to confirm: regrouped headings, Phase headings as Heading 3, one heading text repeated in the source kept as is.

## 2026-12-05 — Converted the MyChart (eCare) Questionnaires Quick Start Guide onto the template
- Source: sources/2026-12-05-amb-clinician-mychart-questionnaires-quick-start-guide-v2-old.docx (v.2 03.17.2021, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_MyChart_Questionnaires.docx, tools/guides/mychart_questionnaires.py
- Updated: [[Quick Start Guide Conversion Rules]], tools/build_guide.py (live "Page N" references, links to headings, main topics use page-break-before)
- Notes: Only the template header brand word had "Epic" (the source header was the only place); it is a purple blank and none is left in the file. Header line 3 "Ambulatory | Clinician" was inferred from the file name because the source header had no audience line. All nine earlier guides rebuild to text identical to their delivered files.

## 2026-12-06 — Re-received the MyChart PRA tip sheet as an editable .docx; rebuilt on the current builder
- Source: sources/2026-12-06-amb-mychart-practice-environment-tipsheet-docx-11302026.docx (footer 11.30.2026 JMAMB/KK, UW Medicine | FHCC)
- Updated: deliverables/Epic_Training_Quick_Start_Guide_MyChart_PRA_Environment_Tip_Sheet.docx (replaced), [[Quick Start Guide Conversion Rules]]
- Notes: Every sentence in the new source matches tools/guides/mychart_pra.py, so no config change. The rebuilt text equals the version delivered on 2026-11-17; only the layout settings from later builder changes differ. The two web addresses containing "epic" remain, as before.

## 2026-12-07 — Converted the Change Provider on a Multi-Provider Schedule guide onto the template
- Source: sources/2026-12-07-amb-clinician-change-provider-multi-provider-schedule-v1-old.docx (v.1 01.27.2021, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Change_Provider_on_a_Multi_Provider_Schedule.docx, tools/guides/change_provider_schedule.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: "Epic" appeared in the header (source body also repeated the brand line as a heading) and once in the intro sentence; all are purple blanks and none is left in the file. No builder changes.

## 2026-12-08 — Converted the Keyboard Shortcuts for PC reference onto the template
- Source: sources/2026-12-08-amb-clinician-keyboard-shortcuts-pc-v1-old.pdf (v.1 12.30.20CAS-CT, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Keyboard_Shortcuts_for_PC.docx, tools/guides/keyboard_shortcuts_pc.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Header brand word, one heading and eight sentence or table-cell mentions of "Epic" are purple blanks; none left in the file. Six main topics start on new pages per the template, so 4 pages became 7. No builder changes.

## 2026-12-09 — Converted the Keyboard Shortcuts for MAC reference onto the template
- Source: sources/2026-12-09-amb-clinician-keyboard-shortcuts-mac-v1-old.pdf (v.1 12.30.20CAS-CT, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Keyboard_Shortcuts_for_MAC.docx, tools/guides/keyboard_shortcuts_mac.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Header brand word, one heading, and sentence mentions of "Epic" (including "EpicCare") are purple blanks; none left in the file. The sidebar hint became an Efficiency Tip. No builder changes.

## 2026-12-10 — Converted the Nurse Triage Encounters (CARENET) guide onto the template
- Source: sources/2026-12-10-amb-clinician-nurse-triage-carenet-v1-old.docx (v.1 10.01.2021 JM, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Nurse_Triage_Encounters_CARENET.docx, tools/guides/nurse_triage_carenet.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: The source header had no brand line; the template's brand word is a purple blank. Two body mentions of "Epic" are purple blanks; none left in the file. No builder changes.

## 2026-12-11 — Converted the How to View Plan of Care Reports guide onto the template
- Source: sources/2026-12-11-amb-clinician-how-to-view-plan-of-care-reports-v1-old.docx (v.1 04.14.21, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_How_to_View_Plan_of_Care_Reports.docx, tools/guides/plan_of_care_reports.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: The header brand word and two body mentions of "Epic" are purple blanks; none left in the file. Source step 3 (a statement) became a bullet, so the guide has 10 steps instead of 11. No builder changes.

## 2026-12-12 — Converted the How to Filter Chart Review Using the Exclude Option guide onto the template
- Source: sources/2026-12-12-amb-clinician-filter-chart-review-exclude-v1-old.docx (v.1 09.20.2021, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Filter_Chart_Review_Exclude_Option.docx (and a short-named copy Filter_Chart_Review_Exclude_Option.docx), tools/guides/filter_chart_review_exclude.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left in the file. No builder changes.

## 2026-12-13 — Converted the Creating and Customizing Preference Lists guide onto the template
- Source: sources/2026-12-13-amb-clinician-create-customize-preference-lists-v1-old.docx (v.1 01.22.2021, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Create_and_Customize_Preference_Lists.docx (and short-named copy Create_and_Customize_Preference_Lists.docx), tools/guides/preference_lists.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left in the file. All 4 procedures keep every step (source numbering restarts per section). Source steps 7, 9 and others that state a result stay as steps. No builder changes.

## 2026-12-14 — Converted the Direct Scheduling with eCare (MyChart) guide onto the template
- Source: sources/2026-12-14-amb-clinician-direct-scheduling-ecare-mychart-v1-old.docx (v.1 01.22.2021, UW Medicine | SCCA)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Direct_Scheduling_with_eCare_MyChart.docx (and short-named copy Direct_Scheduling_with_eCare_MyChart.docx), tools/guides/direct_scheduling.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left in the file. The source has no hints, so the guide has no callout boxes. No builder changes.

## 2026-12-15 — Converted the Document an Outpatient Pulmonary Function Test Charge guide onto the template
- Source: sources/2026-12-15-amb-clinician-document-outpatient-pft-charge-v1-old.docx (v.1 01.19.2021)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Document_an_Outpatient_PFT_Charge.docx (and short-named copy Document_an_Outpatient_PFT_Charge.docx), tools/guides/pft_charge.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left. All 8 steps kept. No builder changes.

## 2026-12-16 — Converted the Use Express Lanes to Streamline Visit Documentation (Rooming Staff) guide onto the template
- Source: sources/2026-12-16-use-express-lanes-streamline-visit-documentation-rooming-staff-old.docx (no header or version in source)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Use_Express_Lanes_Rooming_Staff.docx (and short-named copy Use_Express_Lanes_Rooming_Staff.docx), tools/guides/express_lanes.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: "Epic" appeared only in the source footer, which the template footer replaces; none is left in the file. Application and audience flagged to the user. No builder changes.

## 2026-12-17 — Converted the Lab Clinic Collect, UW Medicine guide onto the template
- Source: sources/2026-12-17-amb-clinician-lab-clinic-collect-uw-medicine-v3-old.docx (v.3 06.23.2021, UW Medicine)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Lab_Clinic_Collect.docx (and short-named copy Lab_Clinic_Collect_UW_Medicine.docx), tools/guides/lab_clinic_collect.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left. All 9 steps kept. No builder changes.

## 2026-12-18 — Converted the How to Create and Route a Plan of Care guide onto the template
- Source: sources/2026-12-18-amb-clinician-create-and-route-plan-of-care-v3-old.docx (v.3 04.19.21)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Create_and_Route_a_Plan_of_Care.docx (and short-named copy Create_and_Route_a_Plan_of_Care.docx), tools/guides/create_route_plan_of_care.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Header brand word and two body mentions of "Epic" are purple blanks; none left in the file. All 20 steps kept (8 create, 5 route, 7 cosign). No builder changes.

## 2026-12-19 — Converted the Documenting Collection Task for Path/Pap/HPV Specimens In-Clinic guide onto the template
- Source: sources/2026-12-19-amb-clinician-collection-task-path-pap-hpv-in-clinic-v3-old.docx (v.11.19.2021)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Documenting_Collection_Task_Path_Pap_HPV_Specimens.docx (and short-named copy Collection_Task_Path_Pap_HPV_InClinic.docx), tools/guides/path_pap_hpv_collection.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left. 7 steps in the first topic, 13 in the second; no steps merged or dropped. No builder changes.

## 2026-12-20 — Converted the Document Historical Immunizations Not Available From WAIIS guide onto the template
- Source: sources/2026-12-20-amb-clinician-document-historical-immunizations-waiis-v2-old.docx (v.2 02.16.2022)
- Created: deliverables/Epic_Training_Quick_Start_Guide_Document_Historical_Immunizations_Not_in_WAIIS.docx (and short-named copy Document_Historical_Immunizations_WAIIS.docx), tools/guides/historical_immunizations.py
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Only the header brand word had "Epic"; it is a purple blank and none is left. All 14 steps kept. No builder changes.

## 2026-12-21 — Studied the Epic Training Exercise Booklet template
- Source: sources/2026-12-21-epic-training-exercise-booklet-template.docx (pasted by user)
- Created: [[Epic Training Exercise Booklet Template]]
- Updated: wiki/index.md
- Notes: Spec only; no booklet built yet. Questions to the user are open before the first conversion.

## 2026-12-21 — Agreed exercise booklet conversion rules with the user
- Updated: [[Epic Training Exercise Booklet Template]]
- Notes: Two rounds of questions answered; rules are listed on the template page. No booklet built yet; builder for this template is still to be written.

## 2026-12-22 — Converted AMB Clinician In Basket Exercise Booklet
- Source: sources/2026-12-22-amb-clinician-in-basket-exercise-booklet-v2-old.docx
- Updated: [[Epic Training Exercise Booklet Template]]
- Notes: First booklet built (tools/build_booklet.py). Output: deliverables/Epic_Training_Exercise_Booklet_In_Basket.docx. No "Epic" left; validation passed. All steps kept.

## 2026-12-23 — Converted AMB Clinician Documenting and Pending Medication Refill Requests
- Source: sources/2026-12-23-amb-clinician-documenting-pending-medication-refill-requests-v2-old.docx
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Header brand word was the only "Epic"; none left. All 34 steps kept. No builder changes.

## 2026-12-24 — Converted AMB Clinician Pre-Procedure, Final Verification and Specimen Collection guide
- Source: sources/2026-12-24-amb-clinician-document-preprocedure-final-verification-specimen-collection-v3-old.docx
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Header brand word was the only "Epic"; none left. All 18 steps kept. No builder changes.

## 2026-12-25 — Converted AMB Clinician In-Clinic Non-Sedation Quick Start Guide
- Source: sources/2026-12-25-amb-clinician-in-clinic-non-sedation-quick-start-guide-v3-old.docx
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: Largest guide so far (11 pages, 28 headings). "Epic" in header brand, a hint and a step became purple blanks; none left. All steps kept. No builder changes.

## 2026-12-26 — Converted AMB Clinician Allergy Immunotherapy Charges
- Source: sources/2026-12-26-amb-clinician-allergy-immunotherapy-charges-v1-old.pdf
- Updated: [[Quick Start Guide Conversion Rules]]
- Notes: 2-page guide, 6 steps/bullets kept. No "Epic" in source. No builder changes.
