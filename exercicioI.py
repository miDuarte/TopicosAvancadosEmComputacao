texto = "Hello word!"
dic={}
for i in texto:
    if i in dic:
        dic[i] += 1
    else:
        dic[i] = 1
for i in dic:
    print( i + ": " + str(dic[i]) )
print(dic)