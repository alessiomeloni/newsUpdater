# newsUpdater

> A tiny newsroom with one employee, and the employee is a loop.

A Telegram bot that reads the ANSA headlines and posts them on a channel, with photo, summary and link. It writes every title in a text file, so it never tells you the same news twice.

Yes, the database is a text file. It is called `news.db`, to look professional.

## Try it

Put your bot token and your [NewsAPI](https://newsapi.org) key in `newsupdater.py`.

```sh
uv run --no-project --python 3.11 --with-requirements requirements.txt newsupdater.py
```

`NewsUpdater0.1` is the first version. I kept it, as you keep baby photos.

## What changed since then

- The code: nothing. `requirements.txt` asks for an old `emoji`, because the new one removed the names that I used.

The first commit is the code as I wrote it, without keys and personal data. The second commit is the small push that it needed to start again.

## Vintage code, handle with care

I wrote this in 2018 and 2019, when I was a kid with a lot of enthusiasm and very little experience.
No AI, no autocomplete that thinks for you: only me, a search engine and too many `print()`.

It is not perfect. There are strange names, brave decisions and comments that I would not write today.
But every line was typed by hand, and today almost nobody does that anymore.
So I keep it like an old vinyl record: it crackles a bit, and that is why it is beautiful.
