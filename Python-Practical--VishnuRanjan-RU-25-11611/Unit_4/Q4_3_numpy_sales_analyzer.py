# Name:  Vishnu Ranjan
# Roll Number (ERP): RU-25-11611
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)                      # reproducible output
stores = ["Store A", "Store B", "Store C", "Store D"]

# ---- 1. Create 1D array of 120 values and reshape ----
data_1d = np.random.randint(1000, 5000, size=120).astype(float)
sales = data_1d.reshape(30, 4)          # 30 days x 4 stores
weekly = sales[:30].reshape(3, 10, 4)   # (3, 10, 4) view as required

# Introduce a few invalid values (NaN) to demonstrate masked replacement
sales[3, 1] = np.nan
sales[17, 2] = np.nan
sales[25, 0] = np.nan

print("1D array shape      :", data_1d.shape)
print("Matrix shape        :", sales.shape)
print("Weekly view shape   :", weekly.shape)
print("First 5 days:\n", sales[:5])

# ---- 2. Replace invalid values with the column median ----
col_medians = np.nanmedian(sales, axis=0)
print("\nColumn medians (ignoring NaN):", col_medians)
invalid_mask = np.isnan(sales)
print("Invalid values found:", invalid_mask.sum())
sales = np.where(invalid_mask, col_medians, sales)     # broadcasting
print("NaN left after cleaning:", np.isnan(sales).sum())

# ---- 3. Row-wise and column-wise statistics ----
print("\n--- Column-wise (per store) ---")
print("Sum   :", sales.sum(axis=0).round(2))
print("Mean  :", sales.mean(axis=0).round(2))
print("Std   :", sales.std(axis=0).round(2))
print("Best day index per store (argmax):", sales.argmax(axis=0))

print("\n--- Row-wise (per day), first 5 days ---")
print("Sum   :", sales.sum(axis=1)[:5].round(2))
print("Mean  :", sales.mean(axis=1)[:5].round(2))
print("Std   :", sales.std(axis=1)[:5].round(2))
print("Best store per day (argmax):", sales.argmax(axis=1)[:5])

# ---- 4. Slicing ----
weekly = sales.reshape(3, 10, 4)
print("\nWeek 2, all stores (10 days x 4):\n", weekly[1].round(0))
print("Store C (index 2), all days of week 3:\n", weekly[2, :, 2])
print("Last 7 days, Store A & B:\n", sales[-7:, :2])

# ---- 5. Boolean indexing: outliers above the 90th percentile ----
p90 = np.percentile(sales, 90)
outliers = sales[sales > p90]
print(f"\n90th percentile = {p90:.2f}")
print("Number of outliers:", outliers.size)
print("Outlier values    :", np.sort(outliers))
days, store_idx = np.where(sales > p90)
for d, s in zip(days, store_idx):
    print(f"  Day {d + 1:>2}, {stores[s]}: {sales[d, s]:.0f}")

# ---- 6. Broadcasting ----
total_per_store = sales.sum(axis=0)
share = sales / sales.sum(axis=1, keepdims=True) * 100     # % share per day
print("\nPercentage share of first 3 days:\n", share[:3].round(2))
print("Row sums of share (should be 100):", share[:3].sum(axis=1).round(2))

with_tax = sales * 1.18                                      # add 18% tax to all
print("\nFirst 3 days with 18% tax:\n", with_tax[:3].round(2))

normalized = (sales - sales.mean(axis=0)) / sales.std(axis=0)   # z-score per store
print("\nNormalized (z-score) first 3 days:\n", normalized[:3].round(3))
print("Normalized column means ~0:", normalized.mean(axis=0).round(6))
