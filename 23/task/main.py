def add_product(products,product):
    if product not in products: #not in - ne soderjit  , tipo otsutstvuet
        products.append(product)

shopping_list = ["bread"]

add_product(shopping_list, "milk")
add_product(shopping_list, "milk")
add_product(shopping_list, "apples")

print("Shopping list:", shopping_list)