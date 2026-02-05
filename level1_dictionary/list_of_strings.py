a =['adbc','sdfg','dddc','adbc']
fi = {}
for x in a:
    if x in fi:
        fi[x] += 1
    else:
        fi[x] = 1
print(fi)