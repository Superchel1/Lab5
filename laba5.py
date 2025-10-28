M = 80
m1 = 400
g = 9.81
print("m2 \t a ускорение")
for m2 in range(100, 301, 20):
    a = ((m2-m1) / (m1+m2+M/2)) * g
    print(m2, "\t", round(a, 3))