# Tools a skill can rely on

The names are the ones declared by GrowMore's public Agent Card (29 December 2026). A connection sees only what its role, grant and keys allow, and the
public demo address offers reads and drafts only. `exceptions` and `change_drivers` need the monitoring board, so they may be missing.

| Tool | What it returns |
|---|---|
| `get_shop_context` | The shop's currency, time zone, language, today, warehouses, cash boxes and currencies |
| `find_party` | Customers and suppliers matching the person's words, or a question between them |
| `find_item` | Items matching the person's words, a code or a barcode |
| `find_account` | Postable ledger accounts matching the person's words |
| `daily_sales` | Sales, returns and net per day, and how they were paid |
| `read_report` | One report as the screen shows it: among them `ageing` and `cash_movements` |
| `party_balances` | The largest open balances of customers or of suppliers |
| `party_statement` | One customer's or supplier's lines with running balance |
| `account_statement` | One ledger account's lines with opening and closing balance |
| `profit_and_loss` | Profit and loss for months, with the previous period beside it |
| `change_drivers` | Why a figure moved, as the server's own decomposition |
| `period_pack` | The period's reports, each with its own verdict |
| `exceptions` | The books' problems, each with a severity |
| `list_drafts` | Drafts not yet posted |
| `my_proposals` | The drafts this agent proposed and their state |
| `preview_purchase` | What posting a purchase would write; records nothing |
| `propose_purchase` | A purchase draft that waits for a person |
