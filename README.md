# IT Budget Planning Template

A starter template for planning a small IT budget for the year —
hardware, software, network, support, training, and security items
listed in one place, each with a planned amount, a quarter, a
priority, and a status. The point is simple: a cost that is written
down before the year starts is a plan; a cost that appears from
nowhere in the middle of the year is a surprise.

> **Sample / Demo only.** Every item, amount, date, and note in this
> repo is placeholder example content. Amounts are plain sample
> numbers with no currency — they are not real prices or quotes.
> This is a learning template, not a real budget. Adapt it with
> your own categories, and never put real staff names, vendor
> account numbers, or internal system names in it.

## What's inside

| File | What it is |
| --- | --- |
| `it-budget-planning-template.csv` | IT budget plan template (sample rows) |
| `docs/budget-guide.md` | How to plan an IT budget, step by step |
| `docs/diagram.png` | Sample budget planning flow diagram (demo) |
| `scripts/budget-summary.py` | Starter script: totals, variance, and over-budget items |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `it-budget-planning-template.csv` and replace the sample
   rows with your own planned items. Keep the sample rows as a
   format reference or delete them.
2. Read `docs/budget-guide.md` and work through the five parts:
   list, estimate, prioritise, approve, and review.
3. Run the summary script to see planned vs actual totals, the
   variance for each category and quarter, and any item that went
   over its planned amount:

   ```bash
   python3 scripts/budget-summary.py it-budget-planning-template.csv
   ```

4. An item with no planned amount is not in the budget, whatever
   anyone remembers agreeing. If it is not in the plan, it needs
   an approval before it is bought — not an apology afterwards.

## The five parts (in brief)

1. **List** — write down everything the team expects to need this
   year, before anyone talks about money. Renewals first: the
   licences and support contracts that will expire whether anyone
   remembers them or not.
2. **Estimate** — put a planned amount on every item, even a rough
   one. A rough number written down beats an exact number nobody
   recorded.
3. **Prioritise** — mark each item High, Medium, or Low. When the
   money runs short, the Low items wait — decided in advance, not
   argued about in the moment.
4. **Approve** — a second person checks the plan before it becomes
   the budget. The person who wants an item is not the only person
   who approves it.
5. **Review** — compare planned vs actual every quarter. An item
   that cost more than planned is recorded with the reason, so
   next year's estimate starts from reality.

## License

MIT — see `LICENSE`.
