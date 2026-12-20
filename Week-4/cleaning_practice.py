import pandas as pd

df = pd.read_csv("dirty_movies.csv")

print("Количество пропусков:")
print(df.isna().sum())

# Очистка
df_clean = df.drop_duplicates()
df_clean = df_clean.dropna(subset=["Название"])
df_clean["Режиссер"] = df_clean["Режиссер"].fillna("Неизвестно")
df_clean = df_clean.sort_values(by="Рейтинг", ascending=False)

print("\nОчищенная таблица:")
print(df_clean)

# Сохранение
df_clean.to_csv("clean_movies.csv", index=False)