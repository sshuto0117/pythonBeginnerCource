students = [
    {"class": "A", "name": "Tanaka", "score": 80},
    {"class": "B", "name": "Sato", "score": 90},
    {"class": "A", "name": "Suzuki", "score": 60},
    {"class": "C", "name": "Takahashi", "score": 70},
    {"class": "B", "name": "Ito", "score": 100},
    {"class": "X", "name": "Sasaki", "score": 100},
]

classMap = {}

for s in students:
    cls = s["class"]
    # print(cls)
    if cls not in classMap:
        classMap[cls] = []
        print(classMap)
        
    classMap[cls].append(s["score"])
    print(classMap)

for cls, score in classMap.items():
    ave = sum(score) / len(score)
    print(f"{cls} の平均点は {ave} 点です．")

from collections import defaultdict

classMap = defaultdict(list)
print(classMap)
for s in students:
    classMap[s["class"]].append(s["score"])
    print(classMap)
for cls, score in classMap.items():
    ave = sum(score) / len(score)
    print(f"{cls} の平均点は {ave} 点です．")