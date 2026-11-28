# Дан список товаров. Каждый товар представлен словарём с названием и ценой. 
# Напиши функцию most_expensive(products), которая возвращает название самого дорогого товара.

products = [
    {"name": "ручка", "price": 30},
    {"name": "тетрадь", "price": 80},
    {"name": "альбом", "price": 120}
]

def most_expensive(products):
    result=products[0]
    for product in products:
        if product["price"]> result["price"]:
            result=product

    return result["name"]

print(most_expensive(products))