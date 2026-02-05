d ={"a":1,"b":2}
d["c"]=3
d["b"]=4
d.pop("b","Key not found")
print(len(d),"count no of key-value pairs")
keys_list = list(d.keys())
dict_values = list(d.values())
print("Values", dict_values)
print("Keys",keys_list)

print(d)