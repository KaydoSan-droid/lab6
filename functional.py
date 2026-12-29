# Функціональна парадигма: map() і filter() для обробки колекції
dishes = [("Борщ", 95), ("Піца Маргарита", 180), ("Салат Цезар", 130),
          ("Лимонад", 45), ("Стейк", 320)]

prices = list(map(lambda dish: dish[1], dishes))
discounted = list(map(lambda price: round(price * 0.9, 2), prices))
expensive = list(filter(lambda dish: dish[1] > 100, dishes))
expensive_names = list(map(lambda dish: dish[0], expensive))

print("Ціни:", prices)
print("Ціни зі знижкою 10%:", discounted)
print("Страви дорожче 100 грн:", expensive_names)
print("Початковий список не змінено:", len(dishes), "страв")
