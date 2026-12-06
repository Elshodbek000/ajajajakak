
import random

print("=" * 40)
print("       SONNI TOP O'YINI")
print("=" * 40)

ism = input("Ismingizni kiriting: ")

print(f"\nSalom, {ism}!")
print("Men 1 dan 100 gacha son o'yladim.")
print("Uni topishga harakat qiling!")

sirli_son = random.randint(1, 100)
urinish = 0

while True:
    taxmin = input("\nSonni kiriting: ")

    if not taxmin.isdigit():
        print("Iltimos, faqat son kiriting!")
        continue

    taxmin = int(taxmin)
    urinish += 1

    if taxmin < sirli_son:
        print("Kattaroq son kiriting!")
    elif taxmin > sirli_son:
        print("Kichikroq son kiriting!")
    else:
        print("\nTABRIKLAYMAN!")
        print(f"{ism}, siz to'g'ri topdingiz!")
        print(f"Urinishlar soni: {urinish}")
        break

print("\nO'yin tugadi. Rahmat!")