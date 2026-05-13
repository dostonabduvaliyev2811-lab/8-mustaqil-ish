import os
#https://github.com/dostonabduvaliyev2811-lab/8-mustaqil-ish.git
fayl_nomi = "natijalar.txt"


fayl = open(fayl_nomi, mode="a", encoding="utf-8")

while True:
    ism = input("Talabaning ism-familiyasi (to'xtash uchun 'exit' deb yozing): ")
    if ism.lower() == 'exit':
        break
    
    ball = input(f"{ism} necha ball oldi? ")

    fayl.write(ism + "," + ball + "\n")

fayl.close()


talabalar = []
if os.path.exists(fayl_nomi):
    with open(fayl_nomi, mode="r", encoding="utf-8") as f:
        qatorlar = f.readlines()
        for qator in qatorlar:
            ism_f, ball_f = qator.strip().split(",")
            talabalar.append({"ism": ism_f, "ball": int(ball_f)})

if talabalar:
  
    talabalar.sort(key=lambda x: x['ball'], reverse=True)

    jami_ball = 0
    for t in talabalar:
        jami_ball += t['ball']
    
    ortacha_ball = jami_ball / len(talabalar)
    eng_yaxshi = talabalar[0] 

    hisobot = open("kurs_hisoboti.txt", mode="w", encoding="utf-8")
    hisobot.write("ONLAYN KURS NATIJALARI TAHLILI\n")
    hisobot.write(f"Umumiy talabalar: {len(talabalar)} ta\n")
    hisobot.write(f"O'rtacha ko'rsatkich: {ortacha_ball} ball\n")
    hisobot.write(f"Eng yuqori natija: {eng_yaxshi['ism']} ({eng_yaxshi['ball']} ball)\n")
    hisobot.write("-" * 20 + "\n")

    hisobot.write("Muvaffaqiyatli yakunlaganlar:\n")
    for t in talabalar:
        if t['ball'] >= 60:
            hisobot.write(f"- {t['ism']}: {t['ball']} ball\n")
    
    hisobot.close()
    print("Barcha hisobotlar 'kurs_hisoboti.txt' fayliga yozildi.")
else:
    print("Faylda ma'lumot yo'q!")
