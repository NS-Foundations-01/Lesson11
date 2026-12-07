dostlar = []

a = int(input("Do'stlaringiz sonini kiriting -> "))
for i in range(a):
    dostlar.append(input(f"{i+1}-do'stingizni kiriting -> "))

print(dostlar)

for dost in dostlar:
    print(dost)