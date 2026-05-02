import pandas as pd

votes = ["apple", "banana", "apple", "orange", "banana", "apple", "apple", "apple", "orange"]

s = pd.Series(votes)
counts = s.value_counts()

leader = counts.index[0]
top_3 = counts.head(3)

df = pd.DataFrame({
    "Фрукт": counts.index,
    "Кількість": counts.values
})

print(df)
print()
print("Лідер:", leader)
print()
print("Топ-3")
print(top_3)
