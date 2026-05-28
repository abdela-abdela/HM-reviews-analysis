import pandas as pd

# Ladda och merga alla CSV-filer
all_files = [
    "run1.csv",
    "run2.csv",
    "run3.csv",
    "run4.csv",
    "run5.csv",
    "run6.csv",
    "run7.csv",
    "run8.csv",
    "run9.csv",
    "run10.csv",
    "run11.csv",
    "run12.csv",
]

df = [pd.read_csv(f) for f in all_files]
combined = pd.concat(df, ignore_index=True)

print(f"Totala antal recensioner med dupletter: {len(combined)}")

# Ta bort alla dupletter
combined = combined.drop_duplicates(subset=["reviewId"])

print(f"Totala antal unika recensioner: {len(combined)}")

# Behåll relevanta kolumner
df_clean = combined[[
    "date",
    "reviewId",
    "ratingValue",
    "reviewTitle",
    "reviewText",
]]

# Ändra namnen på kolumnerna
df_clean.columns = [
    "date",
    "review_id",
    "rating",
    "title",
    "review",
]

# Spara åter till en csv-fil
df_clean.to_csv("hm_reviews.csv", index=False)
