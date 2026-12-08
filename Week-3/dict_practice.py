user_profile = {
    "name" : "Torex",
    "age" : 16,
    "city" : "не скажу где живу (простите)",
    "hobby" : "гитара, рисование, анимация, книги"
}

print (f"Привет, меня зовут {user_profile ["name"]}, мне {user_profile ["age"]}лет, я {user_profile ['city']}.")

user_profile ["goal"] = "Стать AI-фрилансером" 
user_profile ["age"] = 17

for key, value in user_profile.items():
    print (f"{key}: {value}")