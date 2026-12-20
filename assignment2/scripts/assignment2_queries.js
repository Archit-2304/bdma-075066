// FORE BDMA Assignment 2 | Roll No. 075066
// Database: online_retail_analytics | Collection: retail_transactions
// Import data/processed/online_retail_clean.csv before running.
// invoiceDate is imported as an ISO date string; convert with $toDate for date operations.
const c = db.getSiblingDB("online_retail_analytics").retail_transactions;

// Sanity checks
print("Q0 total cleaned rows"); printjson(c.countDocuments({}));
print("Q0 customer IDs present"); printjson(c.countDocuments({customerId: {$ne: null}}));

// BUSINESS PROBLEM 1: Customer Purchase Behaviour & Revenue Contribution
// Population: completed-sale lines with known CustomerID.
// Unit: customer; purchase frequency = distinct invoice count.
const customerPipeline = [
  {$match: {customerId: {$ne: null}}},
  {$group: {
    _id: {customerId: "$customerId", invoiceNo: "$invoiceNo"},
    orderRevenue: {$sum: "$revenue"},
    units: {$sum: "$quantity"}
  }},
  {$group: {
    _id: "$_id.customerId",
    invoiceCount: {$sum: 1},
    revenue: {$sum: "$orderRevenue"},
    units: {$sum: "$units"}
  }},
  {$addFields: {
    avgOrderValue: {$divide: ["$revenue", "$invoiceCount"]},
    customerType: {$cond: [{$gt: ["$invoiceCount", 1]}, "Repeat", "One-time"]}
  }},
  {$sort: {revenue: -1}}
];
print("Q1 top 10 customers"); printjson(c.aggregate(customerPipeline.concat([{$limit: 10}])).toArray());

const segmentPipeline = [
  {$match: {customerId: {$ne: null}}},
  {$group: {
    _id: {customerId: "$customerId", invoiceNo: "$invoiceNo"},
    orderRevenue: {$sum: "$revenue"}
  }},
  {$group: {
    _id: "$_id.customerId",
    invoiceCount: {$sum: 1},
    revenue: {$sum: "$orderRevenue"}
  }},
  {$group: {
    _id: {$cond: [{$gt: ["$invoiceCount", 1]}, "Repeat", "One-time"]},
    customers: {$sum: 1},
    revenue: {$sum: "$revenue"},
    invoices: {$sum: "$invoiceCount"}
  }},
  {$group: {
    _id: null,
    segments: {$push: {type: "$_id", customers: "$customers", revenue: "$revenue", invoices: "$invoices"}},
    totalRevenue: {$sum: "$revenue"}
  }},
  {$unwind: "$segments"},
  {$project: {
    _id: 0, customerType: "$segments.type", customers: "$segments.customers",
    invoices: "$segments.invoices", revenue: "$segments.revenue",
    revenueSharePct: {$multiply: [{$divide: ["$segments.revenue", "$totalRevenue"]}, 100]}
  }},
  {$sort: {revenueSharePct: -1}}
];
print("Q2 repeat vs one-time customer segments"); printjson(c.aggregate(segmentPipeline).toArray());

// BUSINESS PROBLEM 2: Product Performance & Geographic Sales Analysis
// Revenue = sum(quantity * unitPrice); quantity is units; invoice count is distinct invoices.
const productPipeline = [
  {$group: {
    _id: {stockCode: "$stockCode", description: "$description"},
    unitsSold: {$sum: "$quantity"},
    revenue: {$sum: "$revenue"},
    invoiceSet: {$addToSet: "$invoiceNo"}
  }},
  {$project: {
    _id: 0, stockCode: "$_id.stockCode", description: "$_id.description",
    unitsSold: 1, revenue: 1, invoiceCount: {$size: "$invoiceSet"}
  }},
  {$sort: {revenue: -1}},
  {$limit: 10}
];
print("Q3 top 10 products by revenue"); printjson(c.aggregate(productPipeline).toArray());

const countryPipeline = [
  {$group: {
    _id: "$country",
    unitsSold: {$sum: "$quantity"},
    revenue: {$sum: "$revenue"},
    invoiceSet: {$addToSet: "$invoiceNo"}
  }},
  {$group: {
    _id: null,
    countries: {$push: {
      country: "$_id", unitsSold: "$unitsSold", revenue: "$revenue",
      invoiceCount: {$size: "$invoiceSet"}
    }},
    totalRevenue: {$sum: "$revenue"}
  }},
  {$unwind: "$countries"},
  {$project: {
    _id: 0, country: "$countries.country", unitsSold: "$countries.unitsSold",
    revenue: "$countries.revenue", invoiceCount: "$countries.invoiceCount",
    revenueSharePct: {$multiply: [{$divide: ["$countries.revenue", "$totalRevenue"]}, 100]}
  }},
  {$sort: {revenue: -1}}
];
print("Q4 country performance"); printjson(c.aggregate(countryPipeline).toArray());

// Reconciliation: sum line revenue from MongoDB; compare with prepared source total.
print("Q5 reconciliation"); printjson(c.aggregate([
  {$group: {_id: null, rows: {$sum: 1}, totalRevenue: {$sum: "$revenue"},
    units: {$sum: "$quantity"}, invoices: {$addToSet: "$invoiceNo"}}},
  {$project: {_id: 0, rows: 1, totalRevenue: 1, units: 1, distinctInvoices: {$size: "$invoices"}}}
]).toArray());
