import pandas as pd

data = {
    "Название": ["Молот", "Геракл", "Последний зов"],
    "Год": [2000, 2010, 2013],
    "Рейтинг": [7.5, 8.2, 8.0]
}

df = pd. DataFrame (data)

print (df.head(2))
print (df.shape)
print (df.describe ())