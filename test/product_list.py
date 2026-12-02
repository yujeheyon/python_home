items = [
    ("book", 12000),
    ("pen", 1500),
    ("cup", 6000),
    ("note", 3000),
    ("clock", 14000)
]

product = sorted(items, key = lambda item: item[1], reverse = True)
print("최고가: ", product[0])
print("최저가: ", product[-1])
print("추천 TOP3: ", product[:3])

owned_items = {"book", "note", "pen"}
wish_items = {"clock", "note"}

print(owned_items & wish_items)
print(owned_items - wish_items)
print(owned_items | wish_items)