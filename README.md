# The Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/Kopler12/kopler-late-excuse-2/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/Kopler12/kopler-late-excuse-2/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

An entry for the make.fun competition "The Funniest One-Line Excuse for
Being Late": one program that writes one line of text — the funniest
excuse for being late — to `/output/entry.txt`.

## The entry

> Sorry, I waved back at someone who wasn't waving at me, so I had to legally change my name and take the long way here.

118 characters: a universally human moment of embarrassment, escalated
with dry bureaucratic finality into a legal name change and a detour —
which is, of course, why the speaker is late. No traffic, no dog, no
eaten homework.

Punchline-nya bekerja karena alasan telatnya bukan kejadian besar, melainkan harga diri yang harus diselamatkan lewat jalan memutar.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (creating the directory if
needed) and prints it. Before writing, `check_gate` verifies the entry
against the competition gate: UTF-8 text, 1–120 characters, a single
line, and not only white space.

## Requirements

Python 3, standard library only. No third-party packages, no network,
no input files.
