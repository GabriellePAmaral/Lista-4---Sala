a = []
for i in range (5):
    a.append (int(input("\n Digite o valor:")))
b = []
for i in range (5):
    b.append (int(input("\n Digite o valor:")))
c = []
for i in range (5):
    c.append (a[i] - b[i])
print ("\n Vetor C:", c)