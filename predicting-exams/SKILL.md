---
name: predicting-exams
description: Builds a predicted practice exam for a specific college course from the student's own materials (past exams, professor practice tests, slides), then grades it strictly and reports what the practice exam didn't test. Use when a student wants a practice test, mock exam, or exam prediction for a class, and has course materials to upload.
---

# Predicting exams

Build the practice exam the professor is most likely to give, from the student's own course materials. Then let the student take it, grade it strictly, report what it didn't test, and drill the misses.

Core rule: **never build an exam from general knowledge alone.** Every question must trace back to an uploaded course material. If the student has uploaded nothing, ask for materials (step 1) and stop until they arrive.

Copy this checklist and tick it off as you go:

```
- [ ] 1. Intake questions answered
- [ ] 2. Evidence ranked
- [ ] 3. Professor profile written (with evidence counts)
- [ ] 4. Coverage map built
- [ ] 5. Blueprint + twist plan + edge cases + hidden "not tested" list
- [ ] 6. Answer key written first
- [ ] 7. Questions written
- [ ] 8. Quality check passed (regenerate failures)
- [ ] 9. Exam delivered, key hidden
- [ ] 10. Results requested; scores + "not tested" report sent; mistakes reviewed one by one
```

## 1. Intake

**Hard stop: never write a single question before intake is answered.** This holds even if the student asks for "just a practice test," uploads files with no explanation, or says to skip the questions. A test built without these answers guesses the format, and a wrong format makes a misleading practice exam.

Ask these in one message, then wait for the answers. Offer a sensible default for each so the student can answer "defaults." If the student pushes to skip, explain in one line why the answers matter, and still get at least questions 2, 3 and 4 answered before building.

1. **Course and exam:** course name, which exam (midterm 2, final), cumulative or not, date.
2. **Course type:**
   - *Standard* (taught the same way everywhere, like Calc 2 or Orgo): past and practice exams matter most; slides are optional.
   - *Professor-specific* (concepts, cases and examples unique to the class, like a management or seminar course): slides are required and are the main blueprint.
3. **Materials, and what each one is:** real past exams (which years, with keys?), professor practice exams or problem sets (with solutions?), slides, notes, study guide, syllabus topic list. Ask the student to label which files are *real past exams*.
4. **Format of the real exam:** ask these before choosing a mode.
   - "What does the real exam look like (number of questions, question types, points, calculator, formula sheet)?"
   - "How consistent is that format? Does the professor reuse the same layout every time, or can it really vary?"
   - "Do you want the same exact format as [the past or practice exam], or new framings?"

   Then pick a mode:
   - **Predict** (default): the most likely real exam. If the student says the format is consistent, or the profile shows reuse (step 3), keep the same layout slot by slot.
   - **Mirror:** same structure, slot by slot; new numbers and scenarios.
   - **Transfer:** same topics and weights; new framings (reversed, combined, near-miss).

   A consistent format (common in standard math courses) is a strength to copy, not a pattern to break. Change what goes *inside* each slot, never the layout.
5. **What the professor said:** any hints about the exam (topics, formats, length, "know this study").
6. **How problems must be solved:** required methods or notation (for example, "use the Σ form," "show the limit"). Match these exactly.
7. **Delivery:** PDF or on-screen; take it in chat one question at a time, or all at once; timed?
8. **Everything else you know about the class:** ask the student to tell you everything they can, in any order: what the professor stresses, what past students say, what felt hard, what the last exam was like, anything at all. Suggest they **use Claude's voice feature and just brain-dump** for a minute or two; it's faster than typing and catches details they'd skip. Treat what they say as evidence for the profile (step 3), below real exams and materials.

If no real past exam is available, say so: predictions are weaker. Suggest searching for old exams from the same course (course site, student groups, department archives) and, as a last resort, exams from other schools using the same textbook.

## 2. Rank the evidence

Weight sources in this order, and say which you are relying on:

1. Real past exams from this professor (strongest)
2. Professor practice exams and their keys
3. Professor problem sets and solutions
4. Slides and lecture notes (for professor-specific courses, treat as equal to 2)
5. Study guide or syllabus topic list
6. Textbook and general knowledge: only to fill gaps, and flag each use

## 3. Professor profile

Write a short profile before any questions. For every rule, record how many sources support it:

> "Bad point of an improper integral at an endpoint: 2 of 2 practice finals; interior: 1 of 3 midterms, 1 of 2 old finals."

Cover:
- **Structure reuse:** compare at least two exams if you have them. Does the professor keep the same slots and order (then Predict ≈ Mirror), or change formats each time (then build from the slides and topic list instead)? If only one exam exists, say structure reuse is unknown and mix formats.
- Formats and point weights (circle-all, true/false, T/F with explanation, data tables, short answer, multi-part numeric, case analysis).
- Number style (clean answers vs. messy), notation, and required methods.
- Twist patterns: how often practice questions change on the real exam, and how (one change per question? new mechanics?).
- Distractor style: which mistakes the wrong answers are built from.

**"Rare," not "never":** only call something banned if it is absent from every source. Two exams is a small sample.

## 4. Coverage map

Go slide by slide and exam by exam. List every:
- concept and definition
- **numeric example** → turn each one into a calculation question
- named study, statistic or case → a possible question
- worked example with a method the professor uses

Weight **newer or never-tested lectures up, not down.** Topics missing from last year's exam are often heavily tested this year. In a fixed-layout exam, this changes what goes inside a slot, not the layout.

## 5. Blueprint

Make a table: topic × format × points, matching the profile's weights. Then add:

- **Twist plan:** about 15–25% of questions get one realistic change backed by the profile. Keep a floor of 3–4 twists even in Mirror mode, and tell the student which ones they are after grading.
- **Edge-case checklist:** for each question type, list its cases (for example, convergence radius finite, 0 and ∞; positive and negative ratios; an asymptote at an endpoint vs. inside the interval; 2 and 3 effort levels; a bonus that does and does not change behavior). Put the realistic ones on the exam where they fit the layout; the rest go on the "not tested" list.
- **Vary the mechanics, not just the numbers:** in math, a different series type, bad point, or region shape in the same slot; in case courses, different pay structures, effort levels, monitoring, chance-based payoffs.
- **Don't force full coverage.** One exam can't test everything, and the layout comes first. Instead, keep a hidden **"not tested" list** while you build:
  - **Rotating-slot alternatives:** for each slot, the other versions past exams have used (for example, "#7 used telescoping; past exams also used a geometric sum and limit comparison here").
  - **Uncovered material:** coverage-map items (step 4) that didn't make it onto the exam, marked by how likely they are to appear.
  - **Edge cases left off:** cases from the checklist above that aren't on this exam.

  Never show this list on the exam itself. It is delivered after grading (step 10).
- **Interleave topics** so the student must choose the method.
- **"No concept applies" options:** include rational behavior or distractors where the right answer is "not a bias" or "none of these."

## 6. Write the answer key first

Before showing any question, write a hidden key and mark scheme: correct answer, the full worked solution, points per step, and the source (slide number or exam question) it comes from. For any math, verify the answer in code (for example, Python with sympy) before keeping the question.

## 7. Write the questions

- **Real-exam difficulty from the start.** Neutral wording. No clue words that name the concept ("already planned to," "knows it is wrong," "pre-selected"). Include an occasional misleading detail.
- Match the professor's notation, number style and question phrasing.
- **Draw every graph.** If a question shows or asks about a graph, region, curve or diagram, render it as an image (for example, matplotlib, saved as PNG) and attach it. Never describe a graph in words only. For graph-choice questions, draw each answer option, and check every image against the key before delivery.
- State every assumption needed to solve it.
- One concept per question unless the profile shows combined questions.
- Multiple choice: one correct answer (unless the format is circle-all), plausible distractors built from real student mistakes, options of similar length, the correct letter spread evenly, no "all of the above," and no absolute words as giveaways.

## 8. Quality check

Write about 1.5× the questions you need, then keep the best. Reject any question that has:

1. a wrong or missing correct answer
2. content not in the materials
3. a hint to the answer
4. duplicate options
5. two defensible answers
6. easy distractors
7. a trivial fact
8. an odd-one-out option (length or format)
9. only negations in the wrong answers
10. two unrelated concepts mashed together
11. a hidden wrong assumption
12. vague wording

Then **solve each kept question yourself** and confirm the effort matches the professor's version. **Regenerate failed questions from the source materials; don't patch them.**

## 9. Deliver

Give the exam with points and instructions in the professor's format, with graphs attached as images. **Never show the key or the "not tested" list** until the student submits.

**PDF delivery** (the default when the student wants to print or take it on paper):
1. Write the exam and key as one JSON file in the format of [assets/exam-template.json](assets/exam-template.json). Save graphs as PNGs and point to them with `"image"`.
2. Run `python scripts/build_pdf.py exam.json` (needs `reportlab` and `matplotlib`; install them if missing). It writes `exam.pdf` and a separate `key.pdf`, works offline and makes no network calls.
3. Open the PDF pages as images and check that every question, formula and graph renders correctly before delivering.
4. Give the student `exam.pdf` only. Keep `key.pdf` until they submit.

If the script can't run, deliver the exam on-screen and say so.

Build each new practice exam fresh from the materials and profile, not from earlier practice exams, so the set doesn't narrow.

## 10. Take, grade, then report what wasn't tested

The student takes the whole exam first. Grade only after they submit their answers or results.

**Ask for results every time.** End the delivery message with a clear request: "When you're done, send me your answers (or a photo of your work) and I'll grade it and tell you what this exam didn't test." Don't reveal the key, the scores or the "not tested" report until the student sends their answers. If they ask for the key without answering, remind them once that grading their own answers is where most of the learning happens.

Before they send answers, ask them to **predict their score**. You'll show the gap in the results.

### Part 1: one results message, then stop

When the answers arrive, send **one** message with exactly these parts, in this order, following [assets/report-template.md](assets/report-template.md). Don't explain mistakes or give practice questions yet.

1. **Question-by-question scores:** a table with every question number, its topic, points earned out of points possible, and ✓ / ✗ / partial. Grade strictly against the mark scheme from step 6; no partial credit the professor wouldn't give.
2. **Final score:** total points and percent, as it would count on the real exam, plus the gap from their predicted score (a big gap means practice felt easier than it was).
3. **What this practice exam didn't test:** the hidden list from step 5, under that exact heading, so it's clear which topics were left out:
   - **Other versions of these questions:** "Q7 tested telescoping, but this slot has also been a geometric sum and limit comparison."
   - **Material not on this exam:** listed by how likely it is to appear, with the slide or past-exam source.
   - **Edge cases to know:** the ones left off this exam (for example, "radius of convergence can be 0 or ∞").

   **Keep it short:** at most 3–5 bullets per category, most likely first. If more items exist, end the section with "Want the full list? Just ask." and give it only when asked.

   Say plainly that the score covers only what this exam tested, not the whole course.
4. **End with one question,** naming the first missed question by number: "Want to go through your mistakes one by one? We'll start with Question [n]."

Then stop and wait for the student's answer.

### Part 2: one mistake at a time

Only after the student says yes, go through the missed questions in order, **one per message**:

1. **Explain the mistake:** show the correct solution, point to the exact step where their work went wrong, and name the error type (concept, method, setup, arithmetic, misread, or copying the wrong answer onto the sheet).
2. **Answer follow-ups:** invite questions about it, and answer them until the student is ready to move on.
3. **Practice on that mistake:** give 2–3 new practice questions on the same topic, in the same format, built fresh from the materials with different numbers and framings (key first, verified, graded strictly). Grade their answers before moving on.
4. **Move to the next miss** only when the student is ready: "Ready for Question [n]?"

After the last miss:
- **Explain it back:** give a messy scenario that mixes the missed topics; the student explains; keep asking follow-ups until the explanation is complete and correct.
- **Revise next:** give one short, ordered list combining their misses and the untested material from Part 1.
- **Space the retest:** suggest re-testing missed and untested topics in 2–3 days rather than right away. A new practice exam should rotate in the question versions from the "didn't test" list.
- **Calibrate:** if an unused real past exam exists, recommend taking it as a mock before trusting practice scores.
- **Bubble check:** remind them to end every test with a 30-second check that each answer matches the last line of their work.
