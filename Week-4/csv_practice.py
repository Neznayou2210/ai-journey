import pandas as pd

df = pd.read_csv("movies.csv")

print("Первые 3 строки:")
print (df.head(3))

print("\nИнформация о таблице:")
print (df.info())

print("\nФильмы с рейтингом выше 8.7:")
high_rated = df[df["Рейтинг"] > 8.7]
print(high_rated)

high_rated.to_csv("top_movies.csv", index=False)
print("\nФайл top_movies.csv сохранен!")