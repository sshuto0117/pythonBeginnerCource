# try:
#     number = int(input("数字を入力してください :"))
#     print(f"100を{number}で割ると {100 / number} です")
# except:
#     print("エラーが発生しました．入力内容を確認してください．")


# try:
#     val = int(input("分母を入力"))
#     result = 10 / val
# except ZeroDivisionError:
#     print("0で割ることはできません！")
# except ValueError:
#     print("数字以外が入力されました！")

input = ["100", "200", "error", "300", "apple", "50"]
sum = 0
for i in input:
    try:
        sum += int(i)
    except:
        continue
print(sum)

result = {'apple': 220, 'banana': 170, 'orange': 150}
# max = -1
# max_fruit = -1 
# for i in result:
#     if max < result[i]:
#         max = result[i]
#         max_fruit = i
# print(f"最も売れたのは {max_fruit} です．")

max_fruit = float("-inf")
max_fruit = max(result, key=result.get)
print(max_fruit)

best_item = max(result.items(), key = lambda x:x[1])
print(f"{best_item[0]}が{best_item[1]}で最も売れている．")