"""
Add a New Price column (Sale increased by 7%) to an Excel sheet
and plot Sale vs New Price.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save charts without opening a window
import matplotlib.pyplot as plt
import pandas as pd

# 1. Read Excel file
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "project_1.xlsx"
df = pd.read_excel(file_path)

# 2. Display first 5 rows
print(df.head())

# 3. Add New Price column
df["New Price"] = df["Sale"] * 1.07

# 4. Display updated data
print(df.head())

# 5. Save updated data into new Excel file
new_file = base_dir / "project_1_updated.xlsx"
df.to_excel(new_file, index=False)

# 6. Create chart
plt.figure(figsize=(10, 5))
plt.plot(df["Sale"], label="Existing Sale", marker="o")
plt.plot(df["New Price"], label="New Price after 7%", marker="o")

# 7. Add chart details
plt.title("Sale vs New Price")
plt.xlabel("Record Number")
plt.ylabel("Amount")
plt.legend()
plt.grid(True)
plt.tight_layout()

# 8. Save chart image
chart_path = base_dir / "sale_new_price_chart.png"
plt.savefig(chart_path)
plt.close()

# 9. Success message
print("Updated Excel file saved successfully:", new_file.name)
print("Chart saved as:", chart_path.name)
