---
title: Quick Start Guide Conversion Rules
aliases: [QSG conversion, rebuild old guides on template]
tags: [template, process, documentation]
created: 2026-10-06
updated: 2026-12-12
sources: [sources/2026-10-06-amb-clinician-rooming-a-patient-nurse-v3-old.pdf, sources/2026-11-09-amb-bcma-faq-v8-old.docx, sources/2026-11-17-procedure-documentation-tipsheet-old.docx, sources/2026-11-17-amb-mychart-practice-environment-tipsheet-old.pdf, sources/2026-11-30-amb-ancillary-how-to-create-a-note-speech-therapy-v2-old.docx, sources/2026-12-01-amb-bcma-tip-sheet-v3-old.docx, sources/2026-12-02-amb-bcma-slicerdicer-reports-tip-sheet-v1-old.docx, sources/2026-12-03-amb-health-maintenance-follow-up-dates-v1-old.docx, sources/2026-12-04-amb-anti-amyloid-checklist-v1-old.docx, sources/2026-12-05-amb-clinician-mychart-questionnaires-quick-start-guide-v2-old.docx, sources/2026-12-06-amb-mychart-practice-environment-tipsheet-docx-11302026.docx, sources/2026-12-07-amb-clinician-change-provider-multi-provider-schedule-v1-old.docx, sources/2026-12-08-amb-clinician-keyboard-shortcuts-pc-v1-old.pdf, sources/2026-12-09-amb-clinician-keyboard-shortcuts-mac-v1-old.pdf, sources/2026-12-10-amb-clinician-nurse-triage-carenet-v1-old.docx, sources/2026-12-11-amb-clinician-how-to-view-plan-of-care-reports-v1-old.docx, sources/2026-12-12-amb-clinician-filter-chart-review-exclude-v1-old.docx, sources/2026-10-06-epic-training-quick-start-guide-template.md]
---

# Quick Start Guide Conversion Rules

Rules the user set for rebuilding old PDF guides on the [[Epic Training Quick Start Guide Template]]. Every guide must follow the template. The user adds screenshots and icons by hand. (pasted by user, 2026-10-06 conversation)

## Decisions
- Output is a .docx built from the template XML, so header, footer bar, styles, TOC field, and callout boxes carry over exactly.
- Strip all template sample text and the "Call Out Boxes" reference section.
- Drop old cover pages. Page 1 is the TOC.
- Header: fill the guide title, then "Application | Audience" from the old guide. The footer is left for the user to update (version, date, initials, org line).
- Heading mapping: Heading 1 is the guide title, Heading 2 is a workflow (main topic, starts a new page), Heading 3 is a subtopic. A fourth level in an old guide becomes Heading 3.
- Steps are numbered lists, each list restarting at 1. Bullets sit at level 2 of the list.
- Bold UI terms as the old guide did.
- Old "Hint:" lines become callout boxes. Time-savers and shortcuts are Efficiency Tip boxes. Troubleshooting or key-step reinforcement are Important Note boxes. Each hint is placed right after its step.
- Screenshots and icons become highlighted placeholders: `[Screenshot: ...]` on its own line after the step, `[icon]` inline. The user replaces them.
- The word "Epic" must not appear anywhere inside a finished guide (visible text, document properties, leftover links). Each spot becomes a purple-shaded blank placeholder `[      ]` (fill C3A6F0; Word has no purple highlight). User instruction, 2026-10-12. In the first guide: header brand line and one callout box. File names still contain "Epic" per the naming rule; not asked to change.
- Edits: fix grammar and typos only. Never merge or drop steps. Report duplicates and oddities to the user.
- Page references: not used in the first guide. Rule unanswered; ask when one appears.

## FAQ-style sources (first seen 2026-11-09, AMB BCMA FAQ)
- "update this as before" means: apply every rule on this page to the new file. The source can be a .docx as well as a PDF.
- Header line 2 uses the source's own title. For an FAQ the template's "Quick Start Guide" suffix is dropped (it would read "FAQ Quick Start Guide"). Header line 3 comes from the source header ("Ambulatory | Clinician").
- Structure: Heading 1 is the source title, one Heading 2 groups the questions ("Frequently Asked Questions"), and each question is a Heading 3 so the TOC lists every question. Putting each question at Heading 2 would force a new page per question.
- The "Q:" and "A:" labels are dropped; the heading style and the plain answer paragraph carry that meaning. Answers stay in Normal style.
- Hyperlinks (email, policy links) are kept as live links. Source text color (grey) is not kept.
- Standalone bullets use the template's bullet level with a 0.5 in indent.
- Screenshots in the middle of an answer become `[Screenshot: ...]` lines at that position. A screenshot the source placed before its text, where the text says "below", goes after the text.
- The footer is not touched: "v1.0 09.28.2026 INITIALS" and "UW Medicine | Fred Hutch" stay for the user to edit, even though the source footer said "v.8 2024.1231 EYL" and "FHCC".

## Tip-sheet sources (first seen 2026-11-17, Procedure Documentation Tip Sheet)
- Header line 2 again uses the source's own title ("Procedure Documentation Tip Sheet", no "Quick Start Guide" suffix). Header line 3 can carry a purple blank when the source names the application as Epic ("[blank] Care Ambulatory | Outpatient Practitioners").
- Source headings map to the template levels by role, not by their old style: the title is Heading 1, workflows are Heading 2, subtopics are Heading 3. A source Heading 1 that is really a workflow ("Charge Capture") becomes Heading 2, and its Heading 2 child becomes Heading 3. A step the source styled as a heading ("Navigate to wrap-up") becomes a numbered step.
- Source bullets that describe actions become numbered steps. "Field = value" lists stay as bullets, because the order is not a procedure. Deeper levels are bullets with extra indent.
- Source boxes keep their meaning: a "!" box becomes an Important Note and an "i" box becomes an Efficiency Tip. A box with no icon that explains the screen becomes an Efficiency Tip.
- Underline used for emphasis is dropped; a button label that was underlined becomes bold. Bold and italic from the source are kept.
- Floating screenshots are placed after the step that the image shows, not where Word anchored them. Side-by-side screenshots become one placeholder each.
- Text that Word split across lines ("atcompletion", a sentence cut in two paragraphs) is rejoined. Comma splices are fixed as in earlier guides.
- Source margins, footer text, and page setup are replaced by the template's.

## Tables and URLs (first seen 2026-11-17, MyChart PRA tip sheet)
- The template defines no data table, so tables copy the callout boxes: 0.5 pt black borders, no shading, bold header row, template body font. The source's purple header fill is not kept. Judgment call; brand purple 38296B with white text is the alternative if the user wants it.
- A table title that spans all columns is a merged first row.
- A source with no separate title page gets Heading 1 from its header title. Two same-level section headings become two Heading 2 main topics, each on its own page, so a one-page source grows to three pages with the TOC.
- A callout's meaning beats its source icon when they disagree. A prerequisite that prevents errors (connect to the VPN first) is an Important Note even if the source drew an "i".
- Headings can hold the purple blank. It also appears in the TOC entry.
- "Epic" inside a URL (host name or path) is left alone: changing it breaks the live link. The link stays, and the user is told. Practice-environment logins in tables are copied exactly.

## Concept lists and mixed cells (first seen 2026-11-30, Speech Therapy note guide)
- A list of definitions (SmartLinks, SmartTexts, and so on) is a bullet list, not numbered steps. Terms stay bold.
- Source "informational" boxes with an "i" icon become Efficiency Tips even when they only explain the screen, as in the Procedure Documentation guide.
- A table cell can hold a sentence plus bullets. A table with an empty top-left cell keeps the empty cell.
- Literal asterisks (a "***" wildcard marker) are written `\\*\\*\\*` in a config so they are not read as bold.
- Obvious typos are fixed (effiency, "on th right-hand", "usedin") and a missing final period is added. Inconsistent product-term capitalization (Smartlist, Smartlink) is made to match the rest of the source.
- Source terms that look odd but are real product names are left alone ("butler" icon).

- Repeat pattern (BCMA tip sheet, 2026-12-01): three source Heading 1s became three main topics under a Heading 1 from the header title, and an unstyled sub-heading ("Adding a New Due Action") became Heading 3. A screenshot that sits between two callouts stays indented with the steps. A callout whose box held a photo keeps the box plus a separate image placeholder after it.

- A source box that points to another guide or a website ("To learn more… refer to…") became an Efficiency Tip with live links (SlicerDicer reports tip sheet, 2026-12-02). Two source hyperlinks with the same address and adjacent text become one link. The template's pointing-hand reference box is still unused; the rule for it is open.

- Source with no brand line in its header (Health Maintenance follow-up, 2026-12-03): the template's header line 1 still gets the purple blank, since the header comes from the template. Consecutive body paragraphs are separated by an empty paragraph, as in the template sample. A source "Hint:" in italics became an Efficiency Tip. Sub-bullets stay under the step the source put them under, even when they read as belonging to the previous step; the user is told.

- Long, loosely styled source (Anti-Amyloid checklist, 2026-12-04, 9 pages to 5): source sections are regrouped into main topics by purpose. A source with one Heading 1 and six Heading 2s became two main topics, each with subtopics. Bold "Phase #1/#2/#3" lead-ins and a mis-styled Phase #3 heading became three Heading 3s. A step the source wrote as a paragraph is numbered only when the section is a clear sequence (the filter and save steps, the favorites steps); descriptive paragraphs stay paragraphs. A paragraph in the middle of numbered steps keeps its indent and does not restart the numbering. Two items run together in one source line are split into two bullets. Text that appeared twice only because of a text-box layout is kept once. "Important:" lines became Important Notes without the prefix.

- Long guide with internal page references (MyChart Questionnaires, 2026-12-05, 26 pages to 6): "Link: Page 12" style references become live links with a PAGEREF field, as the template says page references should be, so the numbers follow the new layout. "See Appendix" becomes a link to the heading. Source headings map straight across (Heading 1 title, Heading 2 workflows, Heading 3 subtopics); an appendix of images is a main topic with one placeholder per image. Hint lines styled as Heading 4 are callouts. The source's own table of contents is dropped, because the template builds one. When the source header has only two lines, header line 3 comes from the file name and the user is told.
- Main topics start a new page with the heading's own page-break-before setting, not a separate break paragraph, so a page that ends exactly full does not leave a blank page.

- A guide that arrives a second time in another format (MyChart PRA tip sheet, PDF on 2026-11-17, then the editable .docx footed 11.30.2026 JMAMB/KK on 2026-12-06): compare the new source with the existing config first. If the text is identical, rebuild with the current builder, replace the delivered file, and tell the user the content did not change and what the new footer date is. The footer stays theirs to edit.

- One-page source whose only heading repeats the guide title (Change Provider on a Multi-Provider Schedule, 2026-12-07): Heading 1 is the title and the intro and numbered steps sit directly under it, with no Heading 2, to avoid two identical headings. The brand word in the body text ("In Epic, a patient's visit...") is a purple blank.

- Reference sheet made of tables (Keyboard Shortcuts for PC, 2026-12-08, 4 pages to 7): each source section is a main topic on its own page, with a lead-in sentence and a table of shortcut and action (or convention and function). Tables use the callout style with no shading. Key names are written in one style ("Ctrl+Page Up", not "CTRL+PAGE UP"). A source with no title on the page gets Heading 1 from its header. Every "Epic" in sentences, headings and table cells is a purple blank.

- Companion sheet for another platform (Keyboard Shortcuts for MAC, 2026-12-09): built the same way as the PC sheet. The sidebar hint beside a table became an Efficiency Tip box under it. Key-cap pictures stay as image placeholders, so the key map inside an image is not retyped. A product name that contains the brand word ("EpicCare") becomes a purple blank followed by "Care", with no space. Short source tables that lack end periods are copied as written.

- Role-based nested steps (Nurse Triage Encounters, 2026-12-10): when one numbered step splits into branches by role (Non-Nursing, Nursing, Provider), the role names are second-level bullets and their actions are third-level bullets under that step, not separate headings. An italic side note inside the nesting becomes an Efficiency Tip box; a source header without a brand line still gets the template's purple blank. The source's header title keeps its own wording, with its stray hyphen spacing fixed.

- Statement styled as a step (View Plan of Care Reports, 2026-12-11): a source sentence that was numbered as a step or styled as a heading but only describes something ("The Library contains Operational and Analytical reports") becomes a bullet under the step before it, so the numbered steps are only actions. The user is told because the step count changes. Every "Hint:" in that source, even an underlined one, became an Efficiency Tip.

- Concept-then-procedure source (Filter Chart Review Using the Exclude Option, 2026-12-12): two source Heading 1s became two main topics under a Heading 1 from the header title, and the plain-styled sub-headings ("Chart Review Displays", "Filtering Data in a Tab") became Heading 3s. A procedure label that the source made a bullet ("To Filter Data in a Tab") is a lead-in line above the numbered steps. A stray lone period in the source is dropped. A short-named copy of each finished file is also saved in deliverables/, since the long names had trouble downloading.

## How a guide is built
- tools/run_guide.sh <config.py> <out.docx> builds from the template stored in sources/, renders with LibreOffice, fills TOC page numbers until stable, and validates. A guide's text lives in a config file: tools/guides/rooming.py, tools/guides/bcma_faq.py, tools/guides/procedure_documentation.py, tools/guides/mychart_pra.py, tools/guides/speech_therapy_note.py, tools/guides/bcma_tipsheet.py, tools/guides/bcma_slicerdicer.py, tools/guides/health_maintenance_followup.py, tools/guides/anti_amyloid_checklist.py, tools/guides/mychart_questionnaires.py, tools/guides/change_provider_schedule.py, tools/guides/keyboard_shortcuts_pc.py, tools/guides/keyboard_shortcuts_mac.py, tools/guides/nurse_triage_carenet.py, tools/guides/plan_of_care_reports.py, tools/guides/filter_chart_review_exclude.py. tools/build_guide.py documents the content kinds and inline markup (bold, italic, yellow hand-added markers, purple blank, links, extra bullet levels, data tables, line breaks).
- It clones the template's own callout tables and icons, restarts numbering per list, sets the header, shades the header brand word as the purple blank, and removes the template name and old links from the file internals. Word's F9 refreshes the TOC.
- Regression check: rebuilding the Rooming guide from its config gives text identical to the delivered file.

## Open items
- Page reference and alternate-guide boxes: no rule yet (page numbers in running text now work as live "Page N" fields, see above). The BCMA FAQ says "refer to the BCMA tip sheet" in one answer; it was left as plain text.
- eLearning reference boxes: none in the first guide.
- Procedure tip sheet with four H2 sources (Create and Customize Preference Lists, 2026-12-13): the source Heading 1 stays the Heading 1 and each source Heading 2 is a main topic on a new page. A Heading 3 style used inside a step ("Accept.") was treated as a normal step. Hints that sat in text boxes or floating beside steps became Efficiency Tip boxes. Two inline icons in steps became yellow icon markers. `&apos;` became a plain curly apostrophe. Split lines inside steps were rejoined. (sources/2026-12-13-amb-clinician-create-customize-preference-lists-v1-old.docx)
- Short two-section tip sheet (Direct Scheduling with eCare (MyChart), 2026-12-14): the source Heading 1 stays the title topic, the two Heading 2s are main topics, and the guide fits two pages after the contents page. Sub-bullets under step 2 stay bullets. Bold runs split around spaces in the source ("Scheduling/Template ") were tidied so the bold ends at the word. (sources/2026-12-14-amb-clinician-direct-scheduling-ecare-mychart-v1-old.docx)
- One-page procedure with a boxed side note (Document an Outpatient Pulmonary Function Test Charge, 2026-12-15): the source put an icon plus sentence in a one-row table; it became an Important Note callout placed after the step it followed. Icons inside steps became yellow icon markers at the end of the step. The source header title repeated "Outpatient"; the duplicate was dropped and flagged. The source audience "Ambulatory | Respiratory Clinician" is kept. (sources/2026-12-15-amb-clinician-document-outpatient-pft-charge-v1-old.docx)
- Source with no header block (Use Express Lanes to Streamline Visit Documentation, Rooming Staff, 2026-12-16): header title taken from the source title; audience "Rooming Staff" taken from the file name; application "Ambulatory" assumed and flagged. The footer's "Epic" is not carried over because the template footer is used. Source used Heading 2 for the title and Heading 3 for "Try It Out"; they became the Heading 1 and a Heading 2 main topic. Hand-typed "3." and "4." were turned into real numbered steps. Lettered references such as "(D)" are kept as written, since the screenshots they point to are added by hand. (sources/2026-12-16-use-express-lanes-streamline-visit-documentation-rooming-staff-old.docx)
- Source whose first paragraph sits before its only Heading 1 (Lab Clinic Collect, UW Medicine, 2026-12-17): the Heading 1 is the header title, the opening paragraph and its image go under it, and the two source headings (one a Heading 1, one a Heading 2) became main topics. A step stating "It is IMPORTANT to..." stays a numbered step with IMPORTANT in bold, not a callout. Three side hints became Efficiency Tips. A blank image reference in the source became a screenshot placeholder after the step. (sources/2026-12-17-amb-clinician-lab-clinic-collect-uw-medicine-v3-old.docx)
- Source with three Heading 1 sections and mis-styled headings (How to Create and Route a Plan of Care, 2026-12-18): the header title is the Heading 1, an intro paragraph sits under it, and the three source Heading 1s became main topics. A sentence the source split across a Heading 1 body line and a Heading 2 ("...required to create a / Plan of Care.") was rejoined into one paragraph. A Heading 2 on the last words of a sub-sub-step ("Accept.") was rejoined to that bullet. "Epic" in two hints became purple blanks. Hints with an icon became Efficiency Tips; a hint with no hand-off meaning stays a tip. (sources/2026-12-18-amb-clinician-create-and-route-plan-of-care-v3-old.docx)
- Long source with text-box artifacts (Documenting Collection Task for Path/Pap/HPV Specimens In-Clinic, 2026-12-19): the header title is the Heading 1 and the two source Heading 1s are main topics, the second starting a new page. A Note that the source repeated twice (a text-box duplicate) is kept once. A Heading 4 used as a hint became an Efficiency Tip. "Auto- print" was fixed to "auto-print"; stray bold splits such as "Search**** field" were repaired. Sub-bullets that followed a hint (not a step) became unnumbered bullets under that hint so no step is invented. The two image captions in text boxes (BAR CODE REQUISITION / ORDER REQUISITION) became the labels of their screenshot placeholders. "Follow steps 8-10 above" still points at the right steps. (sources/2026-12-19-amb-clinician-collection-task-path-pap-hpv-in-clinic-v3-old.docx)
