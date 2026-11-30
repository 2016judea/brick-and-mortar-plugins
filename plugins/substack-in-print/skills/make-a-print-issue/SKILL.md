---
name: make-a-print-issue
description: Turn a writer's Substack into a printed magazine with a public-domain artist in residence, using the Substack in Print connector. Use when someone says "print my Substack", "make a magazine from my newsletter", "a print edition of my posts", "what would it cost to print my Substack", or names a Substack and asks for an issue.
---

# Make a print issue

The writer is the editor. Claude does the reading and the legwork; the writer makes the three choices: the essays, the artist, the title.

## The sequence

1. **Read the archive.** `read_substack_archive` with their handle or URL. Page with `cursor` until you have the whole run, or at least the last year.
2. **Read before choosing.** Open the likely pieces with `read_substack_post`. Choose from the text, not the titles.
3. **Propose the essays.** A first issue is 4 to 8 pieces. Favour self-contained, titled essays that stand without the week's news, and a mix of lengths. Leave out link roundups, announcements and anything paywalled (only the free preview prints). Give one line per pick saying why it earns paper. Let them swap.
4. **Propose three artists in residence.** Each one has to fit what the writer actually writes about, and say how in one line. Check each with `find_artist_works` before naming them: only propose an artist who comes back with enough public-domain works to fill the plates sharply. The writer picks one.
5. **Lay it out.** `lay_out_issue` with the chosen posts in reading order, the artist, and a title if they gave one. Show the returned link in full: that page is where they page through the issue and order copies.
6. **Price questions** go to `price_print_run` (or the shortcut tools). Quote prices exactly as returned.

## The bar

- Every essay chosen for a reason the writer would agree with. A list of their five most recent posts is not an edit.
- Artists who rhyme with the writing. Three different directions, not three versions of one.
- Nothing printed or charged in the chat: the order happens on the issue page.

## Never

- Generate, describe or offer an AI imitation of any artist's style, or suggest a living artist.
- Estimate a page count or a price yourself.
- Rewrite the writer's essays. They print as written.
