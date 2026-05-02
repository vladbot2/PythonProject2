import pandas as pd
import numpy as np

expenses = np.array([1200, 1500, 800, 600, 1000, 400, 900])

result = {
    "Показник": ["Сума", "Середнє", "Максимум", "Мінімум", "Більше 1000"],
    "Значення": [
        np.sum(expenses),
        np.mean(expenses),
        np.max(expenses),
        np.min(expenses),
        np.sum(expenses > 1000)
    ]
}

df = pd.DataFrame(result)
print(df)
