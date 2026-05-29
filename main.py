import time

class Sekundomer:
    def __init__(self):
        self.start_time = 0
        self.end_time = 0
        self.is_running = False

    def boshlash(self):
        if not self.is_running:
            self.start_time = time.time()
            self.is_running = True
        else:
            print("Sekundomer already running.")

    def to'xtatish(self):
        if self.is_running:
            self.end_time = time.time()
            self.is_running = False
        else:
            print("Sekundomer is not running.")

    def vaqt(self):
        if self.is_running:
            return time.time() - self.start_time
        else:
            return self.end_time - self.start_time

    def qayta_boshlash(self):
        self.to'xtatish()
        self.boshlash()

sekundomer = Sekundomer()

while True:
    print("1. Boshlash")
    print("2. To'xtatish")
    print("3. Vaqt")
    print("4. Qayta boshlash")
    print("5. Chiqish")
    
    x = input("Izoh: ")

    if x == "1":
        sekundomer.boshlash()
    elif x == "2":
        sekundomer.to'xtatish()
    elif x == "3":
        print(f"Vaqt: {sekundomer.vaqt():.2f} sekund")
    elif x == "4":
        sekundomer.qayta_boshlash()
    elif x == "5":
        break
    else:
        print("Izohsiz ma'lumot kiritildi.")
