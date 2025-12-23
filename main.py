print("Juft va toq sonlarni sanash")

matn = input("Sonlarni probel bilan kiriting: ")

if matn.strip() == "":
    print("Hech nima kiritilmadi!")
else:
    sonlar = list(map(int, matn.split()))
    
    juft = 0
    toq = 0
    
    for son in sonlar:
        if son % 2 == 0:
            juft += 1
        else:
            toq += 1
    
    print(f"Juft sonlar: {juft} ta")
    print(f"Toq sonlar: {toq} ta")
