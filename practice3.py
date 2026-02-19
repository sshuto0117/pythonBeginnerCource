students = [
    {"class": "A", "name": "Tanaka", "score": 80},
    {"class": "B", "name": "Sato", "score": 90},
    {"class": "A", "name": "Suzuki", "score": 60},
    {"class": "C", "name": "Takahashi", "score": 70},
    {"class": "B", "name": "Ito", "score": 100},
]
clsssA = []
clsssB = []
clsssC = []

for i in students:
    if i["class"] == "A":
        clsssA.append(i["score"])
    elif i["class"] == "B":
        clsssB.append(i["score"])
    elif i["class"] == "C":
        clsssC.append(i["score"])
    else:
        continue

def calcAve(scoreList):
    scoreSum = 0
    for i in range(len(scoreList)):
        scoreSum += scoreList[i]
    return scoreSum / (1+i)


print(f"Class A: Average {calcAve(clsssA)}")
print(f"Class B: Average {calcAve(clsssB)}")
print(f"Class C: Average {calcAve(clsssC)}")



from datetime import datetime, timedelta

print((datetime.now()+timedelta(days=100)).strftime("%Y年%m月%d日"))


