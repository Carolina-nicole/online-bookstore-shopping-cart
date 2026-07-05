import pandas as pd

books = pd.read_csv("bookstore_small_dataset.csv")

#print(books.head())
#print(books["Book_category"].unique())

categories = books["Book_category"].unique()

#print("Categories:")
#for i, category in enumerate(categories, start=1):
 #   print(f"{i}. {category}")

selected_category = input("Select a category: ").strip()

filtered_books = books[books["Book_category"] == selected_category]
print(filtered_books)