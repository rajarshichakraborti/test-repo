# Wedding operations playbook

This is a generic operational template, not a record of a real wedding. Keep actual values in private local data or authorized private documents. Never commit guest identities, travel details, menus, payment amounts, or private source links.

## Reception readiness

- Reconcile confirmed attendees against the latest guest master, including late additions and declines; deduplicate by private guest ID.
- Track venue access requirements, arrival instructions, accommodation and transport separately. Share only approved guest-facing instructions.
- Confirm catering headcount, minimum guarantee, dietary accommodations, buffet labels, counter layout and staffing with the caterer.
- Track decorator coordination, bar staffing, photography deliverables and outstanding vendor actions. Record owner, deadline, evidence and status for each.
- Track gifts already purchased, outstanding gifts and thank-you notes privately.

## Payment reconciliation

Maintain a private ledger with transaction date, merchant, payment method, amount, currency, payer, receipt reference, event, reimbursement allocation and settlement status. Match receipts against card transactions; split shared bills explicitly. Do not double-count reimbursements or treat a sponsorship transfer as a vendor expense. Distinguish deposits, event-day installments and delivery-linked balances. Flag missing receipts and unverified allocations rather than guessing.

## Event-day operations

Prioritize safety, access issues, vendor blockers and time-sensitive guest requests. Maintain a concise queue of open issues with an owner and next action. Escalate only actionable changes; suppress duplicate alerts. Draft guest communications for human approval; never claim WhatsApp delivery or booking completion without evidence.

## Private source refresh

Before each operational review, reconcile the latest authorized guest master, accommodation tracker, catering plan, vendor confirmations and payment evidence. Record source update times and unresolved discrepancies. This is a manual workflow specification, not an implemented Google Drive or email synchronization feature.

## Private handover

Record event, item, source, last verified time, owner, due date, status and next action in your private tracker. Review these items together before handover.

- Per-event RSVP counts, late additions or declines, access and arrival instructions, accommodation and transport.
- Catering guarantee, dietary requests, buffet labels, counter layout, decorator coordination and bar staffing.
- Photography and video milestones, delivery-linked balances, outstanding invoices, missing receipts and reimbursements.
- Gifts purchased, remaining gifts, thank-you messages and borrowed items to return.

When the hosts are on stage, route urgent access, safety and vendor blockers to the designated operations owner. Include the event, issue, latest verified status, next action and decision deadline. Keep routine items in the queue for the next review. Reuse the existing issue entry when the same blocker recurs. During closure, reconcile open items against private records and add verified deadlines with `closure.py add`.

## Deployment verification

Distinguish committed code, successful CI and actual deployment. Report a deployment only with provider or environment evidence; include commit, timestamp, status and URL when available. A localhost dashboard is not a cloud deployment.
