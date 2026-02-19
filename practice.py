data = [[5, 2, 9, 1, 2], [4, 6, 10, 5, 2], [8, 3, 4]]
ans = []
for x in data:
    for y in x:
        if y % 2 == 0:
            ans.append(y)
ans = set(ans)
print(ans)

sales = [
    {"item": "apple", "price": 100},
    {"item": "banana", "price": 80},
    {"item": "apple", "price": 120},
    {"item": "orange", "price": 150},
    {"item": "banana", "price": 90}
]

print(sales[0]["price"])

sum = 0
for x in sales:
    sum += x["price"]

print(sum)
print(f"合計金額は {sum} 円です．")

apple_count = 0
for x in sales:
    if x["item"] == "apple":
        apple_count += 1

print(f"リンゴの個数は{apple_count}個です．")

result = {}
for x in sales:
    item = x["item"]
    # if x in result:
    if item in result:
        result[item] += x["price"]
    else:
        result[item] = x["price"]
print(result)

def is_valid(password):
    if len(password) >= 8 and password.isalnum():
        print(True)
    else:
        print(False)

is_valid("pass1234")
is_valid("abc")
is_valid("pass_123")