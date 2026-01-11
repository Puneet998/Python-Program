d={
    "name":"python",
    "fees":8000,
    "duration":"8 month"
}
# print(d["name"])
# print(d["duration"])
# for n in d:
#     print(n,"=",d[n])
print(d.get("name"))
print(d.keys())
print(d.values())
print(d.items())
(d.update({"city":"delhi"}))
print(d)
for i in d.values():
    print(i)
for i in d.keys():
    print(i)
for i in d.items():
    print(i)
del d["fees"]
print(d)
print(d.clear())
    