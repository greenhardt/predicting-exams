# predicting-exams

A Claude skill that builds the practice exam your professor is most likely to give, from **your own course materials**. It then grades your answers and tells you what the practice exam *didn't* test.

Use this skill when you have past exams, practice tests or slides for a class and want a realistic practice exam before the real one.

## What it does

1. **Asks about your exam first:** the course, the exam, your materials, and how consistent the real exam's format is.
2. **Studies your materials:** it ranks your evidence (real past exams first), writes a short profile of how your professor tests, and maps every topic.
3. **Builds the exam:** it keeps the real format when the format is consistent, writes the answer key first, checks any math in code, and draws graphs as images.
4. **You take it.** The key stays hidden until you submit.
5. **Grades it strictly,** by topic and format, and names the type of each mistake.
6. **Tells you what it didn't test:** other versions of each question slot, material left off, and edge cases. Then it gives you one ordered revision list.

## Install

### Easiest: paste this into Claude

Copy this prompt into a new Claude chat (Claude.ai, the Claude app, or Claude Code):

```
Install the "predicting-exams" skill for me from
https://github.com/greenhardt/predicting-exams
Read predicting-exams/SKILL.md there, show me what it does, and save it
as one of my skills exactly as written. In Claude Code, put the folder in
~/.claude/skills/predicting-exams/.
```

Claude reads the file first, so you can see what you're installing. In the Claude app you may need to press **Save** on the skill card it shows you.

### Manual install

- **Claude.ai / Claude app:** download `predicting-exams.zip` from the [latest release](https://github.com/greenhardt/predicting-exams/releases/latest), then go to **Settings > Capabilities > Skills** and upload it.
- **Claude Code:** copy the `predicting-exams` folder into `~/.claude/skills/`.

### Use it

Ask, for example: *"Make me a practice final for my calculus class,"* and upload your materials.

## Privacy and safety

- The skill is instructions only: a single `SKILL.md`. It has no scripts, no web links and no network calls.
- It only uses the files you upload in your own chat, and it sends nothing anywhere.
- Read `predicting-exams/SKILL.md` before you install it. That's good practice for any skill.

## Integrity

This skill is for studying. Don't use it on a live, take-home or graded exam.

## License

MIT
