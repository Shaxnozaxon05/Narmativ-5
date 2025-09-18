FAYL = 'students.txt'

def o_qish():
    with open(FAYL, 'r') as f:
        return [i.strip().split(',') for i in f if i.strip() and len(i.strip().split(',')) == 4]

def yozish(data):
    with open(FAYL, 'w') as f:
        for i in data:
            f.write(','.join(i) + '\n')

def barcha_korish():
    print("\n Talabalar Ro'yxati:")
    for s in o_qish():
        print(f"ID: {s[0]}, Ism: {s[1]}, Fan: {s[2]}, Baho: {s[3]}")

def talaba_qoshish():
    id = input("ID: ")
    ism = input("Ism: ")
    fan = input("Fan: ")
    baho = input("Baho: ")
    data = o_qish()
    data.append([id, ism, fan, baho])
    yozish(data)
    print("Talaba muvaffaqiyatli qo'shildi.")

def qidirish():
    id = input("Qidirilayotgan ID: ")
    for s in o_qish():
        if s[0] == id:
            print(f"ID: {s[0]}, Ism: {s[1]}, Fan: {s[2]}, Baho: {s[3]}")
            return
    print("Talaba topilmadi!")

def bahoni_yangilash():
    id = input("ID: ")
    yangi_baho = input("Yangi baho: ")
    data = o_qish()
    yangilandi = False
    for s in data:
        if s[0] == id:
            s[3] = yangi_baho
            yangilandi = True
    yozish(data)
    if yangilandi:
        print("Talabaning bahosi yangilandi.")
    else:
        print("ID topilmadi.")

def ochirish():
    id = input("O'chiriladigan ID: ")
    data = o_qish()
    yangi_data = [s for s in data if s[0] != id]
    if len(yangi_data) < len(data):
        yozish(yangi_data)
        print("Talaba muvaffaqiyatli o'chirildi.")
    else:
        print("Talaba topilmadi.")

while True:
    print("""
 Talabalar Boshqaruv Tizimi
1. Barcha talabalarni ko'rish
2. Yangi talaba qo'shish
3. Talabani qidirish
4. Bahoni yangilash
5. Talabani o'chirish
6. Chiqish""")
    tanlov = input("Tanlang (1-6): ")
    if tanlov == '1': barcha_korish()
    elif tanlov == '2': talaba_qoshish()
    elif tanlov == '3': qidirish()
    elif tanlov == '4': bahoni_yangilash()
    elif tanlov == '5': ochirish()
    elif tanlov == '6':
        print("Dasturdan chiqildi.")
        break
    else:
        print("Notog'ri tanlov!")


