# Practical use cases

All examples are fictional. Run commands from the wedding-planning-agent directory after configuring private data.json. Replace sample dates and guest IDs with verified local values.

## X. Follow up on an RSVP

```bash
python3 wedding_agent.py draft guest-001 --kind rsvp
```

After you add the guest’s international phone number to private data, use `python3 wedding_agent.py whatsapp guest-001 --kind rsvp` to open the draft in WhatsApp. Verify the recipient and text before sending.

## Y. Track a photographer deadline

Replace the fictional date with the deadline agreed with the photographer.

```bash
python3 closure.py add --title "Review wedding album" --due 2027-01-15 --owner Me
python3 closure.py reminders --days 7
```

## Z. Run a daily reminder review

```bash
python3 closure.py reminders --days 7
```

Schedule this command with the instructions in [Closure setup](CLOSURE_SETUP.md). Verify delivery to your private notification destination. For an optional WhatsApp handoff, use `python3 closure.py instinct-reminders --days 7` and review the draft before sending.

## More examples

| If you want to... | Use this | Result |
|---|---|---|
| Remember a photographer deadline | python3 closure.py add --title "Review wedding album" --due 2027-01-15 --owner Me | Saves a local task |
| Track a vendor balance | Add a task with the agreed payment deadline | Reminder only; no payment execution |
| Remember a reimbursement | Add a settlement task with a verified due date | Follow-up appears in reminder list |
| Review the next week | python3 closure.py reminders --days 7 | Upcoming, overdue and undated tasks |
| Review the next month | python3 closure.py reminders --days 30 | Wider deadline window |
| Send yourself a reminder draft through Instinct | python3 closure.py instinct-reminders --days 7 | Opens WhatsApp composer for review |
| Follow up on an RSVP | python3 wedding_agent.py whatsapp guest-001 --kind rsvp | Prefilled guest message |
| Coordinate accommodation | python3 wedding_agent.py instinct guest-001 --kind accommodation | Draft instruction for Instinct |
| View guest dashboard | python3 wedding_agent.py dashboard | Local browser dashboard |
| Check Circles access | python3 wedding_agent.py circles-check | Optional read-only diagnostic; requires provider-issued key and compatible endpoint |

## Example requests for an assistant or Instinct

- "Show me overdue tasks and what needs attention this week."
- "Remind me to review the album on the agreed delivery date."
- "Draft a polite follow-up asking the vendor for an invoice."
- "Help me reconcile shared expenses against receipts; flag missing evidence."
- "Draft a thank-you message for a guest; wait for my approval."
- "Summarize outstanding commitments without exposing financial or guest identifiers."

These are suggested natural-language requests for a separately connected assistant, not commands understood by the local Python CLI. Instinct capabilities depend on its actual configuration. Expense reconciliation and thank-you drafting are manual assistant workflows, not implemented local CLI features.

## Installation and daily routine

See [CLOSURE_SETUP.md](CLOSURE_SETUP.md) for Python, Circles, Instinct and scheduler setup. See [OPERATIONS.md](OPERATIONS.md) for private data handling and reconciliation. Each morning, refresh private records, run reminders, review overdue items, approve any communication, and mark completed tasks done in private data.json. Use cron or Task Scheduler for local recurring checks; notification delivery needs separate configuration. Never send messages, make payments or change bookings without approval. Do not commit real data or credentials. No cloud deployment or live integration is implied.
