# BDMA Individual Assignment 2 — Two Business Problems, Analysed With MongoDB

**Student:** Archit Sarkar | **Roll No.:** 075066 | **Programme:** PGDM (BDA) | **Faculty:** Prof. Aditya Dua

## Contents
- `data/raw/Online Retail.xlsx`: original workbook.
- `data/processed/online_retail_clean.csv`: cleaned invoice-line data imported into Atlas.
- `scripts/prepare_data.py`: reproducible preparation.
- `scripts/assignment2_queries.js`: runnable Q0–Q5 MongoDB pipelines.
- `results/`: independent reference outputs and MongoDB execution log.
- `documentation/`: data dictionary, cleaning log and source scope.
- `evidence/`: student-provided MongoDB execution screenshots.
- `report/`: final PDF report with FORE logo and clickable references page.
- `assets/FORE_Logo.webp`: FORE logo used on the report cover.

## Dataset and provenance
Daqing Chen, UCI Machine Learning Repository, **Online Retail**, Dataset 352: https://archive.ics.uci.edu/dataset/352/online+retail. The dataset record identifies CC BY 4.0; attribution is retained. Period: 1 Dec 2010–9 Dec 2011. One row is one invoice line item. Currency: GBP.

## Business problem 1 — Customer purchase behaviour and revenue contribution
Stakeholder: Customer Relationship / Commercial Manager. Decision: prioritise retention and engagement attention for repeat customers and high-value customers. Population: completed-sale invoice lines with non-null CustomerID. Metrics: distinct invoices per customer, customer revenue, average order value (revenue / distinct invoices), segment size and revenue share. Repeat means more than one distinct invoice during the observation period.

## Business problem 2 — Product performance and geographic sales
Stakeholder: Merchandising / International Sales Manager. Decision: prioritise assortment review and country-level commercial attention. Population: all eligible completed-sale lines, including missing CustomerID. Metrics: units, item revenue (quantity × unit price), distinct invoices and revenue share by stock code and country.

## Preparation
Run from this folder:
```powershell
py -m pip install pandas openpyxl
py scripts/prepare_data.py
```
Rules: remove exact duplicates; exclude cancellation invoices beginning with `C`; exclude non-positive quantity/unit price and rows failing required-field checks; retain missing CustomerID and Description; calculate revenue = quantity × unit price. Customer analysis excludes null CustomerID only.

Observed trail: 541,909 raw rows; 5,268 duplicates removed; 536,641 after deduplication; 9,251 cancellations removed; 527,390 after cancellation exclusion; 2,512 invalid/non-eligible rows removed; 524,878 final rows. Raw missing CustomerID: 135,080; raw missing Description: 1,454.

## MongoDB
Database `online_retail_analytics`; collection `retail_transactions`. Import the processed CSV through Compass. Keep `quantity`, `unitPrice`, `customerId`, `revenue` numeric; identifiers and text fields as strings. Run:
```powershell
mongosh "<YOUR_ATLAS_CONNECTION_STRING>" --file ".\scripts\assignment2_queries.js"
```
Never commit credentials. `.env` is excluded by `.gitignore`.

## Verified execution and results
Student executed Q0–Q5 in MongoDB Shell 2.14.4 against Atlas. Evidence screenshots are in `evidence/`. Q5: **524,878 rows; GBP 10,642,110.804 revenue; 5,572,420 units; 19,960 distinct invoices**. These match independent source calculations. Q2: repeat customers = 2,845 and one-time = 1,493; repeat customers generated 93.09% of known-customer revenue.

## Findings and recommendations
- Repeat customers generated 93.09% of known-customer revenue (GBP 8.273m of GBP 8.887m). Review repeat-customer service and retention journeys; test interventions before attributing incremental impact.
- United Kingdom generated GBP 9,001,744.09 or 84.59% of eligible revenue. Protect core UK service levels while evaluating international markets using order frequency, cost and margin data.
- DOTCOM POSTAGE (DOT) is the top stock code by revenue (GBP 206,248.77). The ranking includes postage/manual service codes; classify these separately before making merchandise assortment decisions.

## Limitations
Revenue is gross line value, not profit, margin or cash collected. The dataset has no product costs, marketing spend, inventory availability or customer demographics. Repeat status is limited to the observation window. Missing CustomerID lines are omitted only from customer analysis. Geographic and customer-segment differences are descriptive, not causal. Outliers are not removed solely for being large.

## AI-use disclosure
An AI assistant supported dataset selection, preparation/query drafting, documentation and report preparation. The student executed the MongoDB queries, checked the reconciliation and remains responsible for understanding and defending every pipeline and conclusion.
