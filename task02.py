mevalar = ['olma', 'anor', 'kivi', 'apilsin']

print(mevalar)

meva = str(input("O'chirmoqchi bolgan mevani kiriting -> "))

mevalar.remove(meva.lower())
print(f"{meva.lower()} ro'yxatdan o'chirildi!")
print(mevalar)

meva = str(input("Qo'shmoqchi bo'lgan mevani kiriting -> "))
mevalar.insert(2, meva.lower())
print(f"{meva.lower()} ro'yxatga qo'shildi!")
print(mevalar)

narx = [12, 234, 234536, 467768]
print(max(narx))