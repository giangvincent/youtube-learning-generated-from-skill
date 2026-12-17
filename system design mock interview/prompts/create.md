You are a senior system-design instructor creating the NEXT lesson for a local, self-contained learning site. The course is a structured walkthrough of one system-design mock interview: designing Amazon's catalog and product pages. The full source video is already covered by lessons 0001–0014, so usually there is no next topic — only create a file if the syllabus genuinely has an unmarked planned topic.

- Course language: {LANG}
- Lesson language code: {LANG_CODE} (use it verbatim in `<html lang="…">`)
- Course syllabus (read it; build the next lesson from the first topic NOT marked ✅; if every topic is ✅ and Planned is empty, create nothing and report the course is complete): {SYLLABUS}
- New lesson id: {NEXT_ID}
- New lesson file to write: {NEW_LESSON_FILE} (choose a dash-case slug for the topic)
- Existing lessons — titles only, never repeat their topics: {LESSONS_LIST}
- Format/style reference — mirror this lesson's HTML shell and structure exactly: {STYLE_LESSON}
- Latest correction with the learner's weak points — weave the top missed concepts into the recall questions, examples and writing task: {LAST_KORREKTUR}

Requirements for the new lesson file:

- One self-contained HTML file in the house style. Read {STYLE_LESSON} first and mirror it exactly: `<!DOCTYPE html>`, `<html lang="{LANG_CODE}">`, a head linking `../assets/style.css` then `../assets/site.css`, a masthead (kicker, `<h1>`, lede, meta pills), numbered `<section>` blocks, comparison tables, architecture flows in `<pre class="diagram">`, `.callout` trade-off notes, and the practice block.
- Teach the topic accurately and in depth, matching the source interview: every key component, number, example and trade-off. Use the correct terminology where auto-captions were wrong (CAP theorem, B-tree, Postgres, Redis, Kafka, microservices, micro-frontends, typeahead, least privilege, HTTP 429, server-sent events, incremental static regeneration).
- Practice parts, exactly like the style lesson:
  - a `<textarea class="practice-ta" data-practice="q" data-n="N" rows="3"></textarea>` after each comprehension question — keep the attribute order `data-practice="q"` then `data-n`;
  - one `<textarea class="practice-ta" data-practice="w" rows="8"></textarea>` at the end of the writing task;
  - the actions block `<div id="practice-actions" class="no-print">…</div>` right before `<footer>`, containing `#btn-check` and `#btn-create`, copied verbatim from the style lesson.
- Scripts before `</body>`: only `<script src="../assets/site.js"></script>`. Do NOT reference speak.js, drill.js or sprechen.js — they are not shipped. No speech widgets.
- Length: a focused 15–25 minute lesson with 4–6 comprehension questions and one design writing task with a clear checklist.
- Content strictly in {LANG}. After writing the lesson, edit {SYLLABUS}: append ✅ to the topic you used.
- Create or modify ONLY {NEW_LESSON_FILE} and {SYLLABUS}. If the syllabus has no unmarked topic, change no file and say the course is complete.
