import pandas as pd

data = {
    "user_id": [1, 2, 3, 4, 5],
    "variant": ["A", "A", "B", "B", "B"],
    "converted": [1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)

conversion_rates = df.groupby("variant")["converted"].mean()

print("Conversion Rates by Variant:")
print(conversion_rates)
