# BDMA Individual Assignments | FORE School of Management

**Student:** Archit Sarkar  
**Roll Number:** 075066  
**Programme:** PGDM – Big Data Analytics (BDA)  
**Course:** Business Data Management and Analytics (BDMA)  
**Faculty:** Prof. Aditya Dua  
**Institute:** FORE School of Management

---

## Repository Overview

This repository contains the implementation, documentation, datasets, MongoDB queries, analytical results and final reports for both individual assignments undertaken as part of the Business Data Management and Analytics (BDMA) course.

The projects demonstrate document-oriented data modelling, data preparation, database management, MongoDB querying, aggregation pipelines, data validation and business-oriented analytics across two distinct domains.

## Assignment Summary

### Assignment 1 – Digital Banking Customer & Account Portfolio Analytics

**Status:** Completed

Designed and implemented a MongoDB-based digital banking customer and account portfolio using a synthetically generated dataset.

**Key highlights:**
- 1,000 customer documents and 1,200 account documents.
- Two related collections: `customers` and `accounts`.
- One-to-many customer-account relationship.
- Data generation, validation and integrity checks.
- MongoDB indexes, queries and aggregation pipelines.
- Customer, account-type, account-status and portfolio analysis.

**Final Report:** `assignment1/BDMA_Assignment_1_Report_075066.pdf`

[View Assignment 1 Repository](./assignment1/)

### Assignment 2 – Online Retail Customer Behaviour & Business Performance Analytics

**Status:** Completed

Implemented MongoDB-based analytics on the UCI Online Retail dataset to evaluate customer purchasing behaviour, product performance and geographical revenue contribution.

**Key highlights:**
- 524,878 processed transaction records imported into MongoDB.
- Repeat versus one-time customer segmentation.
- Customer revenue contribution analysis.
- Top-performing product analysis.
- Country-level sales and revenue analysis.
- MongoDB aggregation pipelines and dataset reconciliation.

**Dataset Source:** [UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)

**Final Report:** `assignment2/075066_Archit_Sarkar_BDMA_Assignment2_Report.pdf`

[View Assignment 2 Repository](./assignment2/)

[View Processed Assignment 2 Dataset](./assignment2/data/processed/online_retail_clean.zip)

---

## Repository Structure

```text
bdma-075066/
│
├── assignment1/
│   ├── data/
│   ├── documentation/
│   ├── evidence/
│   ├── scripts/
│   ├── BDMA_Assignment_1_Report_075066.pdf
│   ├── FORE_Logo.webp
│   └── README.md
│
├── assignment2/
│   ├── assets/
│   ├── data/
│   ├── documentation/
│   ├── evidence/
│   ├── report/
│   ├── results/
│   ├── scripts/
│   ├── 075066_Archit_Sarkar_BDMA_Assignment2_Report.pdf
│   └── README.md
│
└── README.md
```

*The folders contain the respective datasets, implementation scripts, documentation, query results and supporting evidence.*

## Technologies Used

- **MongoDB Atlas** – Cloud database deployment.
- **MongoDB Compass** – Database management and visual query execution.
- **MongoDB Shell (mongosh)** – Query and aggregation execution.
- **Python** – Data generation, preparation and validation.
- **JSON and CSV** – Data representation and storage.
- **GitHub** – Version control and project documentation.

## Reproducibility

Each assignment folder contains its own README with dataset information, preparation methodology, database setup, import instructions, query execution steps and relevant limitations.

MongoDB credentials and connection strings are excluded from the repository for security.

## References

1. [Official BDMA Assignment Instructions – Prof. Aditya Dua](https://adityadua.com/BDMA/assignments.html#project)
2. [UCI Machine Learning Repository – Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)
3. [MongoDB Query Operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
4. [MongoDB Aggregation Pipeline](https://www.mongodb.com/docs/manual/core/aggregation-pipeline/)
5. [MongoDB `$lookup` Operator](https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/)

## AI Usage Disclosure

Generative AI tools were used to assist with project planning, code and query development, documentation, analytical interpretation and report preparation.

The student is responsible for reviewing the implementation, verifying the results, understanding the submitted work and being able to explain and defend the analysis.

---

**Submitted by:** Archit Sarkar  
**Roll Number:** 075066  
**PGDM – Big Data Analytics (BDA)**  
**FORE School of Management**
