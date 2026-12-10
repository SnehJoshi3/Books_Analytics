import pandas as pd

df = pd.read_csv("Books.csv")

df["Inventory_Value"] = df["Price"] * df["Stock"]
df["Stock_Tier"] = pd.cut(
    df["Stock"], bins=[-1, 0, 15, 75, 100],
    labels=["Out of Stock", "Low", "Healthy", "Overstock"]
)
df["Price_Tier"] = pd.qcut(df["Price"], q=3, labels=["Budget", "Mid", "Premium"])


df["Book_Age"] = 2026 - df["Published_Year"]
df["Publishing_Era"] = pd.cut(
    df["Published_Year"], bins=[1899, 1949, 1989, 2014, 2026],
    labels=["Classic", "Mid-Century", "Modern", "Recent"]
)

df["Price_vs_Genre_Avg"] = df["Price"] - df.groupby("Genre")["Price"].transform("mean")
df["Broad_Category"] = df["Genre"].isin(["Non-Fiction", "Biography"]).map(
    {True: "Non-Fiction", False: "Fiction"}
)

df["Title_Word_Count"] = df["Title"].str.split().str.len()
df["Has_Number_in_Title"] = df["Title"].str.contains(r"\d", regex=True)
df["Author_Book_Count"] = df.groupby("Author")["Book_ID"].transform("count")

print(df.head())
print(df.info())
df.to_csv("Updated_books.csv",index=False)