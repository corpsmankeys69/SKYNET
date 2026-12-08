---
title: Epic Training Exercise Booklet Template
aliases: [Exercise Booklet template, Epic exercise booklet]
tags: [template, word, brand, documentation, exercises]
created: 2026-12-21
updated: 2026-12-21
sources: [sources/2026-12-21-epic-training-exercise-booklet-template.docx]
---

# Epic Training Exercise Booklet Template

A Word document (.docx) used to build practice-exercise booklets for Epic training. It belongs to UW Medicine | Fred Hutch and shares the brand look of [[Epic Training Quick Start Guide Template]]. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)

## Page and fonts
- US Letter, 1 inch margins, header 0.3 inch, footer 0.38 inch. The first page has its own layout (no header or footer) and page numbers start at 0, so the contents page is page 1. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)
- Calibri 11 pt body. Heading 1 is Calibri 16 pt bold, Heading 2 is 14 pt, Heading 3 is 12 pt, all in brand purple 38296B. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)
- The cover uses purple 260053: "UW Medicine | Fred Hutchinson Cancer Center" at 12 pt, then "Epic [Application]" in Calibri Light 44 pt, then "[Course Title] Exercise Booklet", with a thick purple rule on the left of the block. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)

## Header and footer (pages after the cover)
- Header: "Epic Training" in bold purple, then "[Course Title] Exercise Booklet", then "Application | Audience" in small type. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)
- Footer: page number centered, version line "v1.0 02.09.2026 INITIALS" at left, "UW Medicine | Fred Hutch" at right, and a purple gradient bar. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)

## Page order
1. Cover.
2. Table of Contents (levels 1 to 3).
3. Optional "Log into Epic" exercise, only for Department Training. It has a note box with a tip-sheet reference, checkbox steps (a hollow bullet), and an 11-row table (User ID, Title, Assigned User Name, Practice Patient's Last Name) with a light blue header row D9E1F2.
4. One Heading 1 per lesson, with Heading 2 exercises. Each exercise has optional instructions, a scenario box, numbered steps with bullet details, and "CHECK YOUR WORK:".
5. "More to Explore" (Heading 1) with extra exercises, then Heading 3 items: Review this Topic, Key Takeaways, Review Questions.
6. "Answer Key" (Heading 1) with "Answers - <Exercise Title>" and "Answers - Review Questions" (Heading 2), and the lesson titles as Heading 3.
(sources/2026-12-21-epic-training-exercise-booklet-template.docx)

## Exercise parts
- Scenario box: a one-cell table with a black border, a person icon, a bold name, a scenario sentence, and bullet details. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)
- Steps: numbered, with bullet details under them. A detail can be a question for the trainee to answer. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)
- CHECK YOUR WORK: underlined label, one line saying what to do, then bullets: what trainees see if they succeed, and what to do if they do not. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)
- Review Questions: a bullet with the question, then a line to write on. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)

## Open questions
- The template numbering in "More to Explore" continues from the previous list (steps start at 4). Unclear if intended. (sources/2026-12-21-epic-training-exercise-booklet-template.docx)

## Agreed conversion rules (2026-12-21)
- Sources can be old exercise booklets (converted) or tip sheets and notes (exercises written from them). (user answer, 2026-12-21)
- Output is .docx. The user adds screenshots and edits the footer; the template footer stays. Images become yellow placeholder lines.
- "Log into Epic" page: included only when the source booklet has it.
- Every "Epic" (cover, header, login page, body text, document properties) becomes a purple-shaded blank. URLs containing "epic" are left alone and the user is told.
- Numbered steps restart at 1 in every exercise.
- Missing answer key, review questions, or key takeaways: keep the heading with an empty yellow placeholder. Never invent answers.
- Scenario box keeps the template's person icon. CHECK YOUR WORK keeps the underlined label, with success and fix bullets from the source wording.
- Each Heading 1 (lesson, More to Explore, Answer Key) starts a new page.
- File names: Epic_Training_Exercise_Booklet_[Title].docx plus a short-named copy.
- All template sample text is stripped. Grammar fixes only; never merge or drop steps; flag oddities.

## Precedents: Outpatient In Basket booklet (2026-12-22)
- Builder: tools/build_booklet.py, run with tools/run_booklet.sh and a config in tools/guides/in_basket_booklet.py. Page numbers: cover is page 0, TOC is page 1. (sources/2026-12-22-amb-clinician-in-basket-exercise-booklet-v2-old.docx)
- Old cover table dropped; the template cover keeps "UW Medicine | Fred Hutchinson Cancer Center".
- Old exercises (H1) became exercises (H2) under the lesson "Managing In Basket Messages"; folder-name subtitle lines kept as bold lines.
- "TRY IT OUT:" labels dropped (the template has none). Hints became callout boxes using the template's single icon box. Sub-steps became lettered sub-steps. Repeated page-header text in the body and duplicate scenario text were dropped.
- Old booklet had no CHECK YOUR WORK, More to Explore, takeaways, review questions or answers: each is a yellow placeholder.
- Open: template "More to Explore" numbering continues from the earlier list; the builder restarts at 1.
