# Data dictionary

One document/row represents one invoice line item. The source is the UCI Online Retail dataset (Dataset 352), period 2010-12-01 through 2011-12-09.

| Field | MongoDB field | Meaning | Type / unit | Missing-value treatment |
|---|---|---|---|---|
| InvoiceNo | invoiceNo | Invoice identifier; source values beginning with C denote cancellation invoices | String | Required |
| StockCode | stockCode | Product/service stock identifier | String | Required |
| Description | description | Product/service description | String | Missing retained as null |
| Quantity | quantity | Units on invoice line | Integer, units | Must be positive for completed-sale analysis |
| InvoiceDate | invoiceDate | Invoice-line timestamp | ISO-8601 string | Required |
| UnitPrice | unitPrice | Price per unit | Decimal, source currency GBP | Must be positive for completed-sale analysis |
| CustomerID | customerId | Customer identifier | Integer | Missing retained; excluded from customer-only analysis |
| Country | country | Customer country recorded by retailer | String | Required |
| Derived Revenue | revenue | Quantity multiplied by UnitPrice | Decimal, GBP | Computed for eligible lines |

## Relationships
The source is a denormalised invoice-line fact table. A customer can appear on multiple invoice lines and invoices; an invoice can contain multiple stock codes; a stock code can appear on multiple invoices. The invoice number, customer ID and stock code act as analytical grouping keys. No separate customer or product master table is supplied, so the analysis does not invent dimensions or join to external records.
