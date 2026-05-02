import pandas as pd
import numpy as np

temperatures = np.array([2, 5, 4, 6, 7, 3, 1])

result = {
    "Показник": ["Середнє", "Максимум", "Мінімум", "Різниця"],
    "Значення": [
        np.mean(temperatures),
        np.max(temperatures),
        np.min(temperatures),
        np.max(temperatures) - np.min(temperatures)
    ]
}

df = pd.DataFrame(result)
print(df)
