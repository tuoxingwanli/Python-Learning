import keyword

names = ["score", "score_2", "2nd_score", "class", "user-name", "成绩"]

for name in names:
    print(name, name.isidentifier(), keyword.iskeyword(name))