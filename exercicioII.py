texto1 = "A vingança nunca é plena, mata a alma e a envenena"
texto2  ="A vingança é um prato que se come quente"
l1 = texto1.split()
l2 = texto2.split()

dic={}
for i in l1:
    if i in l2:
        dic[i] = 1
        
for i in dic:
    print( i + ": " + str(dic[i]) )

print(dic) 