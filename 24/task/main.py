def replace_dish(menu,old_dish,new_dish):
    for i in range(len(menu)):
        if menu[i] == old_dish:
            menu[i] = new_dish

menu = ["soup","pasta","salad"]

replace_dish(menu,"soup","salad")

print("Updated menu:", menu)