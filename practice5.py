members = [
    {"name": "Tanaka", "age": 20, "city": "Tokyo"},
    {"name": "Sato", "age": 25, "city": "Osaka"},
    {"name": "Suzuki", "age": 30, "city": "Nagoya"},
    {"name": "Takahashi", "age": 22, "city": "Tokyo"}
]

checker = []
name = input("名前を入力してください: ")
for m in members:
    if name in m["name"]:
        checker.append(True)
    else:
        checker.append(False)

existCheck = False
for i in range(len(checker)):
    if checker[i] == True:
        print((members[i]))
        existCheck = True
        
if existCheck == False:
    print("見つかりませんでした．")