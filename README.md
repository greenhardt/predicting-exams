# predicting-exams

A Claude skill that builds the practice exam your professor is most likely to give, from **your own course materials**. It then grades your answers and tells you what the practice exam *didn't* test.

Use this skill when you have past exams, practice tests or slides for a class and want a realistic practice exam before the real one.

## What it does

1. **Asks about your exam first:** the course, the exam, your materials, how consistent the real exam's format is, and anything else you know about the class.
2. **Studies your materials:** it ranks your evidence (real past exams first), writes a short profile of how your professor tests, and maps every topic.
3. **Builds the exam:** it keeps the real format when the format is consistent, writes the answer key first, checks any math in code, and draws graphs as images.
4. **You take it.** The key stays hidden until you submit.
5. **Grades it strictly** and tells you what it didn't test: other versions of each question slot, material left off, and edge cases.
6. **Goes through your mistakes one by one,** with practice questions on each, then gives you one ordered revision list.

## Install

### Claude.ai or the Claude app (most reliable)

1. Download [predicting-exams.zip](https://github.com/greenhardt/predicting-exams/raw/main/predicting-exams.zip).
2. Go to **Settings > Capabilities > Skills** and upload the zip.

This installs the whole skill, including the PDF script, and doesn't depend on Claude reaching GitHub.

### Or paste this into Claude

Copy this prompt into a new chat (Claude.ai, the Claude app, or Claude Code). It links straight to the plain-text files, which Claude can read more reliably than the GitHub page:

```
Install the "predicting-exams" skill for me. Read these files first and
show me what the skill does:
https://raw.githubusercontent.com/greenhardt/predicting-exams/main/predicting-exams/SKILL.md
https://raw.githubusercontent.com/greenhardt/predicting-exams/main/predicting-exams/scripts/build_pdf.py
Then save it as one of my skills exactly as written. In Claude Code, put
the whole predicting-exams folder in ~/.claude/skills/predicting-exams/.
```

In the Claude app you may need to press **Save** on the skill card it shows you. If Claude says it can't open the links (GitHub sometimes limits how often they can be read), use the zip above instead.

### Claude Code by hand

Copy the `predicting-exams` folder into `~/.claude/skills/`.

## How to use it

1. **Start the skill first.** In a new chat, type `/predicting-exams`, or just say *"Use the predicting-exams skill to make me a practice exam for my calculus final."*
2. **Answer its questions.** It won't build anything until you do. It asks about your course, the exam, and how consistent the real exam's format is, and tells you which files to upload. Type "defaults" for any you're unsure about. For the last question, use Claude's voice feature and just brain-dump everything you know about the class.
3. **Upload your materials.** Real past exams help most, then professor practice exams, then slides and notes. Label which files are real past exams.
4. **Take the exam.** You get `exam.pdf` (or the exam on-screen). The answer key stays hidden.
5. **Send your answers.** It asks for them when you finish. First you get one results message: your score on every question, your final score, and a clear list of what the exam didn't test.
6. **Go through your mistakes one by one.** It starts with the first question you missed, explains the mistake, answers your follow-up questions, and gives you practice questions on that topic before moving to the next one.

Already have your files ready? You can upload them with your first message, and it will skip straight to the questions it still needs.

## What's in the repo

```
predicting-exams/              the skill (this folder is what you install)
  SKILL.md                     the instructions Claude follows
  scripts/build_pdf.py         turns the exam into exam.pdf and a separate key.pdf
  assets/exam-template.json    the exam format the PDF builder reads
  assets/report-template.md    the layout of the results and "didn't test" report
examples/sample-calc-final/    a finished sample for a made-up calculus class:
                               exam.pdf, key.pdf, post-practice-exam-report.md
predicting-exams.zip           the skill folder, zipped for upload
```

See [examples/sample-calc-final](examples/sample-calc-final) for what you get: a [practice exam](examples/sample-calc-final/exam.pdf), its [answer key](examples/sample-calc-final/key.pdf), and the [report](examples/sample-calc-final/post-practice-exam-report.md) you get after taking it.

## Privacy and safety

- The skill is instructions plus one short PDF script. Neither has web links or network calls.
- `build_pdf.py` only reads the exam file and its graphs, and only writes the two PDFs. It's about 200 lines, so you can read all of it.
- The skill only uses the files you upload in your own chat, and it sends nothing anywhere.
- Read `SKILL.md` and `build_pdf.py` before you install. That's good practice for any skill.

## License

MIT
