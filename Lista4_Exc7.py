a = []
for i in range (10):
    a.append (int(input("\n Digite o valor:")))
b = []
for i in range (10):
    b.append (a[9-i])
print ("Vetor B (invertido):", b)