# var = { "class": 1 , "name": "aaa" }
# print(var)
# print(var["class"])
# print(var.class)
# for k, v in var.items():
#     print(k, v)
var1 = ['as', 12, 564, 'vv']
var2 = list.copy(var1)
# print(type(var2))
var1[0] = 100
char1 = 12
if char1 in var2:
    list.remove(var1, char1)
# list.remove(var1, 100)
# var1.remove(12)
# del var1[0, 2]
for i in var1:
      print(i)
print("================")
for l in var2:
    print(l)