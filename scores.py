import pandas as pd

data = {
    "math": [80, 92, 75, 60, 88],
    "physics": [70, 65, 90, 85, 78],
    "english": [95, 100, 85, 90, 87]
}

df = pd.DataFrame(data)

result = pd.DataFrame({
    "Предмет": df.columns,
    "Середній бал": df.mean().values,
    "Мінімум": df.min().values,
    "Максимум": df.max().values
})

best_subject = df.mean().idxmax()

print(result)
print()
print("Найкращий предмет:", best_subject)
