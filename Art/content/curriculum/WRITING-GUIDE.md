# Writing gap-fill questions (Gummy the Fisherman, Defeat the Monster)

Children in Czech primary schools (ages 6–15) play these on a classroom whiteboard. A student sees ONE sentence with ONE gap and taps one of 2–3 words. It must be fast to read, and **exactly one answer must be right**.

## File: one JSON file per topic, in this folder

Name: the `file` from `topics.json`, e.g. `A1-G09.json` (G = Grammar, V = Vocabulary).

```json
{"level": "A1", "kind": "Grammar", "n": 9, "title": "Present Simple – affirmative", "example": "She plays tennis.",
 "questions": ["She [plays|play|playing] (play) tennis on Fridays.", "…45 strings in total…"]}
```

Copy `level`, `kind`, `n`, `title`, `example` exactly from `topics.json`. Then check it: `python3 validate.py A1-G09.json` (it must print OK).

## Each question

- One sentence (or a short question + answer joined with ` — `) with exactly **one gap**: `[right|wrong1|wrong2]`. **The right answer is always written first.** The game shuffles them.
- **2 wrong answers** as a rule. Use only 1 when the topic has just two forms (a/an, this/that, was/were, is/are…). Never more than 3.
- **Exactly one option can be right.** Read the sentence again with each wrong word in the gap. If any of them is also correct English and makes sense, change the sentence or the option. Watch out for:
  - can/can't, like/don't like, is/isn't, was/wasn't, will/won't, must/mustn't: the context must decide (e.g. "Fish can't walk, but they [can|can't] swim.").
  - he/she/it: give the name or a clue ("Anna is my sister. [She|He|It] is ten.").
  - this/these, a/the, some/any, much/many: make the noun decide.
  - tenses: give a time word (now, every day, yesterday, at the moment, last week, tomorrow).
  - vocabulary: the sentence must point to ONE word ("I wear [gloves|a hat|socks] on my hands in winter."). The wrong words come from the same topic, but plainly don't fit.
- **Hint in brackets** right after the gap, only when the gap is a verb form: `She [plays|play|playing] (play) tennis.` Nowhere else.
- Options are 1–3 words, no `[ ] |` characters inside them. The gap may be at the start, in the middle or at the end.
- British English spelling and words (colour, favourite, mum, flat, autumn, rubber, trousers).
- Child-friendly, everyday situations: school, family, pets, food, games, sport, holidays. Use names like Tom, Anna, Ben, Lucy, Max, Eva, Jakub, Tereza. Now and then the Foxino friends: Stella, Foxino, Pix, Ghost, Rob the robot, Gummy the alien.
- Length: A0 at most 8–10 words (short, concrete, very common words); A1 at most 12–14; A2 at most 16–18. A dialogue may be a bit longer.
- No two questions may be the same sentence. Vary the subjects, verbs and sentence patterns: don't write 45 copies of one pattern.

## The 45 questions, in order

1. Questions 1–15: **easy**: the clearest, shortest, most common words.
2. Questions 16–30: **medium**.
3. Questions 31–45: **harder**: longer sentences, less obvious forms (still the same level and topic).

Cover the whole topic: every form or word named in the title and example (e.g. "am, is, are" → all three; "who/which/that" → all three; "Monday–Sunday" → every day).

## Level

- **A0** (ages 6–9, first contact with English): the simplest words and present tense only.
- **A1** (ages 9–12).
- **A2** (ages 12–15).

Don't use grammar from a higher level in the sentence around the gap.
