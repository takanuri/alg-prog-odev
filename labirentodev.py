labirent = [
    [2, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 1],
    [0, 1, 1, 1, 1],
    [0, 0, 0, 0, 3],
]

x = 0
y = 0

while True:
    for i in range(5):
        for j in range(5):
            if i == x and j == y:
                print("P", end=" ")
            elif labirent[i][j] == 1:
                print("#", end=" ")
            elif labirent[i][j] == 3:
                print("C", end=" ")
            else:
                print(".", end=" ")
        print()

    print("\nW: Yukari\nS: Asagi\nA: Sol\nD: Sag\n")
    hareket = input("Hareket: ").upper()  

    yeni_x = x
    yeni_y = y
    if hareket == "W":
        yeni_x -= 1
    elif hareket == "S":
        yeni_x += 1
    elif hareket == "A":
        yeni_y -= 1
    elif hareket == "D":
        yeni_y += 1
    else:
        print("Gecersiz tus! Lutfen W, A, S veya D tuslarindan birini giriniz.\n")
        continue

    if yeni_x < 0 or yeni_x >= 5 or yeni_y < 0 or yeni_y >= 5:
        print("Labirent disina cikamazsiniz!\n")
        continue

    if labirent[yeni_x][yeni_y] == 1:
        print("Duvara carptiniz! Bu yone gidemezsiniz.\n")
        continue

    labirent[x][y] = 0
    x = yeni_x
    y = yeni_y
    print()
    
    if labirent[x][y] == 3:
        for i in range(5):
            for j in range(5):
                if i == x and j == y:
                    print("P", end=" ")
                elif labirent[i][j] == 1:
                    print("#", end=" ")
                elif labirent[i][j] == 3:
                    print("C", end=" ")
                else:
                    print(".", end=" ")
            print()
        print("\nTebrikler! Cikisi buldunuz.")
        break
