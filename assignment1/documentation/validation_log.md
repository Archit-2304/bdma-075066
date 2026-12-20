# Initial data quality and validation log

| Check | Rule | Result | Action |
|---|---|---:|---|
| Customer document count | Exactly 1,000 | PASS | None |
| Account document count | Exactly 1,200 | PASS | None |
| Customer ID uniqueness | No duplicate customerId | PASS | None |
| Account ID uniqueness | No duplicate accountId | PASS | None |
| Required-field completeness | All defined fields populated | PASS | None |
| Referential integrity | Every account customerId exists in customers | PASS | None |
| Balance range | balanceINR >= 0 | PASS | None |
| Account type | Savings, Current or Fixed Deposit | PASS | None |
| Account status | Active, Dormant or Closed | PASS | None |
| Date sequence | openedAt >= customerSince | PASS | None |
| Interest-rate rule | Current = 0%; other rates within defined bands | PASS | None |
| Account allocation | 800 customers with one account; 200 with two | PASS | None |

No deliberate defects were inserted. This is a generation-time validation record, not evidence of cleaning a dirty source dataset. The report should distinguish validation from cleaning and must not claim that corrections were made when none were necessary.
