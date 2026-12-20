// BDMA Assignment 1 — MongoDB query pack
// Run in mongosh after selecting digital_banking_analytics.
// All data is synthetic; INR figures are generated assumptions.

print("\n=== Q1: Total document counts ===");
print("Customers:", db.customers.countDocuments({}));
print("Accounts:", db.accounts.countDocuments({}));

print("\n=== Q2: Customer sample (projection) ===");
db.customers.find({}, { _id: 0, customerId: 1, fullName: 1, city: 1, age: 1, annualIncomeINR: 1 }).limit(5).forEach(printjson);

print("\n=== Q3: Customers aged 30+ ===");
db.customers.find({ age: { $gte: 30 } }, { _id: 0, customerId: 1, fullName: 1, age: 1, city: 1 }).limit(10).forEach(printjson);

print("\n=== Q4: Customers in Delhi ===");
db.customers.find({ city: "Delhi" }, { _id: 0, customerId: 1, fullName: 1, city: 1 }).limit(10).forEach(printjson);

print("\n=== Q5: Top 10 accounts by balance ===");
db.accounts.find({}, { _id: 0, accountId: 1, customerId: 1, accountType: 1, balanceINR: 1, accountStatus: 1 }).sort({ balanceINR: -1 }).limit(10).forEach(printjson);

print("\n=== Q6: Customers by city ===");
db.customers.aggregate([
  { $group: { _id: "$city", customerCount: { $sum: 1 } } },
  { $sort: { customerCount: -1, _id: 1 } }
]).forEach(printjson);

print("\n=== Q7: Accounts by type ===");
db.accounts.aggregate([
  { $group: { _id: "$accountType", accountCount: { $sum: 1 }, totalBalanceINR: { $sum: "$balanceINR" }, averageBalanceINR: { $avg: "$balanceINR" } } },
  { $sort: { accountCount: -1 } }
]).forEach(printjson);

print("\n=== Q8: Accounts by status ===");
db.accounts.aggregate([
  { $group: { _id: "$accountStatus", accountCount: { $sum: 1 }, totalBalanceINR: { $sum: "$balanceINR" } } },
  { $sort: { accountCount: -1 } }
]).forEach(printjson);

print("\n=== Q9: Customer-account relationship using $lookup ===");
db.customers.aggregate([
  { $lookup: { from: "accounts", localField: "customerId", foreignField: "customerId", as: "accounts" } },
  { $project: { _id: 0, customerId: 1, fullName: 1, city: 1, accountCount: { $size: "$accounts" }, accountTypes: "$accounts.accountType" } },
  { $limit: 10 }
]).forEach(printjson);

print("\n=== Q10: Customers with at least two accounts ===");
db.accounts.aggregate([
  { $group: { _id: "$customerId", accountCount: { $sum: 1 }, totalBalanceINR: { $sum: "$balanceINR" } } },
  { $match: { accountCount: { $gte: 2 } } },
  { $sort: { accountCount: -1, totalBalanceINR: -1 } },
  { $limit: 10 }
]).forEach(printjson);

print("\n=== Q11: Average customer income by occupation ===");
db.customers.aggregate([
  { $group: { _id: "$occupation", customerCount: { $sum: 1 }, averageAnnualIncomeINR: { $avg: "$annualIncomeINR" } } },
  { $sort: { averageAnnualIncomeINR: -1 } }
]).forEach(printjson);

print("\n=== Q12: Referential-integrity check (orphan accounts) ===");
const orphanCount = db.accounts.aggregate([
  { $lookup: { from: "customers", localField: "customerId", foreignField: "customerId", as: "matchedCustomer" } },
  { $match: { matchedCustomer: { $size: 0 } } },
  { $count: "orphanAccounts" }
]).toArray();
printjson(orphanCount.length ? orphanCount[0] : { orphanAccounts: 0 });

print("\n=== Q13: Account balance sanity check ===");
print("Negative-balance accounts:", db.accounts.countDocuments({ balanceINR: { $lt: 0 } }));
print("Missing customer references:", db.accounts.countDocuments({ customerId: { $exists: false } }));

print("\n=== END OF BDMA ASSIGNMENT 1 QUERY PACK ===");
