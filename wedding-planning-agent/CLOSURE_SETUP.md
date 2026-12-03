# Closure agent setup

Install Python 3.10+ and Git. Clone the repository, or pull the latest master in an existing checkout. From wedding-planning-agent, copy data.example.json to data.json only if data.json does not already exist. Keep real records local and never stage data.json or temporary copies.

For a fresh setup on macOS or Linux, run `test -e data.json || cp data.example.json data.json`. In Windows Command Prompt, run `if not exist data.json copy data.example.json data.json`. In PowerShell, run `if (!(Test-Path data.json)) { Copy-Item data.example.json data.json }`.

## Reminders
- python3 closure.py add --title "Review photographer deliverables" --due YYYY-MM-DD --owner "Me" (replace date with actual agreed deadline)
- python3 closure.py reminders --days 7
- python3 closure.py instinct-reminders --days 7

Run `python3 closure.py reminders --days 7` manually first. After scheduling it, verify that the chosen private notification destination receives a test run. Use terminal output for routine review and the Instinct draft only when you choose to share its contents.

Add tasks for outstanding vendor invoices, delivery-linked balances, photo/video delivery, reimbursements, card bill due dates, missing receipts, thank-you messages, gifts, and return of borrowed items. Confirm deadlines from contracts and statements; do not invent them. Mark completed tasks done in private data.json. The reminder command lists overdue, upcoming and undated open tasks.

For daily checks on macOS/Linux, use cron (crontab -e), e.g. 0 9 * * * cd /absolute/path/to/wedding-planning-agent && /absolute/path/to/python3 closure.py reminders --days 7 . Configure a private local notification or cron mail separately; cron output alone is not a push notification. On Windows use Task Scheduler. The computer must be running. No hosted scheduler is installed by this repository.

## Circles and Instinct
Visit https://usecircles.app/en/agents/instinct and follow the provider's current account setup and WhatsApp linking instructions. Verify provider trust and permissions before authorizing; enable only necessary chats. This is a third-party service, not a verified official WhatsApp Business API integration. No Python package installation is required for the local agent. If the provider supplies an Instinct chat number, set settings.instinct_whatsapp_number in private data.json. Run python3 wedding_agent.py instinct-rules to open the rules draft; review and send it yourself. Run python3 closure.py instinct-reminders to open a private reminder draft. Review all contents and the destination before sending. Do not send financial identifiers or private records to untrusted services. If a provider-issued API key is available, set CIRCLES_KEY privately in the shell and use python3 wedding_agent.py circles-check for the existing optional read-only diagnostic; endpoint compatibility is unverified.

## Boundaries
No automatic sending, payments, booking changes, cloud deployment, Gmail or Drive sync. Those require separate authorized integrations. Reconcile private sources manually before adding deadlines. The public repository contains generic workflows only.
