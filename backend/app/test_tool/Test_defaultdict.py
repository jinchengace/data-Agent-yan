from collections import defaultdict

data = [("a", 1), ("a", 2), ("b", 3), ("b", 4)]
d = defaultdict(list)

for k, v in data:
    d[k].append(v)

# 转成普通dict
print(dict(d)) # {'a': [1, 2], 'b': [3, 4]}


# 访问不存在key，自动得到空list
print(d["c"])  # []

e={'a': [1, 2], 'b': [3, 4]}
#print(e["c"])
d['c'].append('hello')
print(d)

# 案例二
words = ["apple","banana","apple","orange","banana","apple"]
# defaultdict 是一个集成了dict的类，后面跟一个数据类型，表示 这个字典的value值是某种类型
count = defaultdict(int)
# 单词统计
for word in words:
    count[word]=count[word]+1
print(count)
print(dict(count))
