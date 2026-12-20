# BDMA Assignment 1 — Digital Banking Customer & Account Portfolio Analytics

## Student details
- Student: Archit Sarkar
- Roll number: 075066
- Programme/section: PGDM / PGDM (BDA) — [confirm section]
- Course: Big Data Management & Analytics (BDMA)
- Faculty: Prof. Aditya Dua

## Project overview
I designed a synthetic digital-banking dataset and implemented it in MongoDB Atlas. The database contains:
- `customers`: 1,000 customer documents
- `accounts`: 1,200 account documents
- Database: `digital_banking_analytics`
- Relationship: one customer to one or two accounts through `customerId`
- Currency: INR
- Generator seed: `20261220`

All records are synthetic and do not represent real customers, bank accounts, balances or bank activity.

## Repository structure
- `data/`: JSON datasets and generation summary
- `scripts/generate_and_validate.py`: reproducible dataset generator and validation
- `scripts/assignment1_queries.js`: 13 MongoDB queries
- `documentation/data_dictionary.csv`: field definitions and rules
- `documentation/validation_log.md`: validation outcomes
- `documentation/QUERY_EXECUTION_GUIDE.txt`: execution instructions
- `evidence/`: genuine screenshots shared from the MongoDB Compass/Shell session
- `BDMA_Assignment_1_Report_Archit_Sarkar.pdf`: final report

## Reproduce the data
Run from this folder:
```powershell
python scripts/generate_and_validate.py
```
The script recreates the JSON datasets and generation summary.

## MongoDB import
Import each JSON array into the matching collection:
```powershell
mongoimport --uri "<YOUR_MONGODB_URI>" --db digital_banking_analytics --collection customers --file data/customers.json --jsonArray
mongoimport --uri "<YOUR_MONGODB_URI>" --db digital_banking_analytics --collection accounts --file data/accounts.json --jsonArray
```
Alternatively, use MongoDB Compass → collection → Add Data → Import JSON or CSV file. Never place a real connection string in this repository. Keep credentials out of screenshots and source files.

## Query execution
Open `mongosh`, select `digital_banking_analytics`, then run the statements in `scripts/assignment1_queries.js`. The script covers counts, projections, filtering, sorting, grouping, aggregation, `$lookup`, and integrity checks.

## Validation and limitations
The supplied dataset and validation log report 1,000 customers, 1,200 accounts, unique identifiers, 800 customers with one account, 200 with two accounts, zero orphan accounts, zero negative balances and zero missing account customer references. Dates are stored as ISO-8601 strings in the imported JSON, not BSON Date values. No artificial dirty records were inserted, so the work is described as generation-time validation rather than correction of a dirty source dataset.

## Evidence note
The screenshots in `evidence/` are genuine images shared from the working MongoDB session. The Q5 video frame shows the query and some top-balance records, but not all ten records clearly in one frame. For a fully legible Q5 evidence capture, rerun Q5 in mongosh and capture the complete output.

## AI use disclosure
Generative AI assistance was used for planning, code/query drafting and review, and documentation preparation. I reviewed the project materials and remain responsible for verifying the data, explaining the design and queries, and defending the submitted work.

## Final submission checks
1. Replace the roll-number placeholder with the correct roll number.
2. Confirm the report and all screenshots match the live MongoDB database.
3. Ensure the instructor can access the GitHub repository.
4. Do not commit MongoDB credentials or `.env` files.
