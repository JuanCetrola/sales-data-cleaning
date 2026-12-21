import pandas as pd

df = pd.read_csv("ventas_desordenadas.csv")
df.columns = df.columns.str.lower().str.replace(" ", "_")

for col in ["customer", "product"]:
    df[col] = df[col].str.strip().str.title()

# Two date formats: ISO and day/month/year
iso = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
dmy = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")
df["date"] = iso.fillna(dmy)

df = df.drop_duplicates()

# Missing values are flagged, not invented
df["needs_review"] = df[["date", "quantity", "unit_price"]].isna().any(axis=1)
df["total"] = df["quantity"] * df["unit_price"]

df.to_csv("sales_clean.csv", index=False)
print(df)
