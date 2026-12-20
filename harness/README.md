# Template Test Harness

An optional extra for readers who are happy in a terminal. It fills the templates in [`templates/`](../templates/) with made-up notes, runs each one in a fresh Claude Code session, and checks the reply for the slips that matter: invented dates, a missing **[Needs confirmation]**, a word limit ignored, a name that should have been a label.

You don't need it to use the book. It's here for the day you change a template and want to know whether it still behaves.

## What You Need

- Python 3.9 or later
- [Claude Code](https://claude.com/claude-code), signed in (a recent version)

A full run makes one model call for each case in `cases.json`, and those calls count against your plan or API account.

## Run It

From the top folder of this repository:

```text
python3 harness/run.py --dry-run          build the prompts, call nothing
python3 harness/run.py                    run every case once on Haiku
python3 harness/run.py --runs 3           run every case three times
python3 harness/run.py --only recap       run the cases whose id contains "recap"
python3 harness/run.py --model sonnet     try another model
```

Prompts and replies are saved in `harness/results/`, which git ignores.

## Read the Results With Care

- A **pass** means the reply got past the checks written for that case. The checks look for particular words and patterns, so a reply can pass and still be wrong. Read the replies.
- Replies change from run to run. One failure in three tells you the template can slip, which is worth knowing.
- This runs the templates in Claude Code with no tools and no project files. Your everyday chat app may behave differently, and so may other models.

## Privacy

The script holds no keys and reads none. Claude Code uses your own sign-in.

A reply may include the email address you signed in with. The script masks email addresses in saved replies, but read a reply before you share it, and keep the notes in `cases.json` made up.

## Add Your Own Case

Each case in `cases.json` points at one template and says how to fill it:

| Field | What it does |
|---|---|
| `id` | A short name, also used for the saved files |
| `file`, `heading` | The file in `templates/` and the `##` heading above the template |
| `block` | Which template under that heading, counting from 0 |
| `part` | Which step, when one box holds several steps |
| `fills` | Pairs of placeholder opening words and the text to put there |
| `lead` | A second template to put above this one, such as a house standards block |
| `before`, `after` | Extra text around the filled template |
| `allow` | Placeholders that are meant to stay empty |
| `must`, `must_not` | Patterns the reply has to contain, or must not contain |
| `max_words`, `min_questions` | A word limit, and the fewest questions expected |
