meme_dict = {
            "КРИНЖ": "Что-то очень странное или стыдное",
            "ЛОЛ": "Что-то очень смешное"
            }
for i in range(5):
    word = input("Введите непонятное слово: ").upper()
    if word in meme_dict:
       print(meme_dict[word])
    else:
        value = input("Введите значение слова")
        meme_dict[word] = value
print(meme_dict)
