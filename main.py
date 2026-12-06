
import pyautogui
import time
import keyboard

ehto = input("1: Puhu, 2: Liiku, 3: Autofarm, 4: Hiiren paikka, 5: Hakkaa farmi, 6: Istutus, 7: Keräys, 8: Juokse farmzi läpi, 9: Tyhjää maa (ei toimi), 10: Laita hiiri näytön keskelle ")

lopetaKoodi = False

def lopeta():
    global lopetaKoodi
    lopetaKoodi = True
    print("piipiojjjdd")
    quit()

keyboard.add_hotkey("e", lopeta)

def kavely():
    print(2)
    pyautogui.hotkey("alt", "tab")
    time.sleep(1)
    pyautogui.keyDown("d")
    pyautogui.keyDown("space")
    for i in range(300):
        time.sleep(0.1)
        if lopetaKoodi:
            pyautogui.keyUp("d")
            pyautogui.keyUp("space")
            return
    pyautogui.keyUp("d")
    pyautogui.keyUp("space")

def kirjoitus():
    print(1)
    time.sleep(1)
    #hiiren_paikka = pyautogui.position()
    #print(hiiren_paikka)
    pyautogui.click(1870, 33)
    pyautogui.typewrite("kissa ja koira im so fast writer cant u see super haker man program")
    pyautogui.press('enter')

def autofarm():
    autofarm_kysymys = input("3. Autofarmi. Haluatko käyttää vanhaa (1) vai uutta (2) metodia? ")
    if autofarm_kysymys == "2":
        autofarm_uusi()

    print("3. Autofarmaus (vanha tapa), 5 iskun blokkien farmaus")
    pyautogui.hotkey("alt", "tab")

    kierrosmittari = 0
    for i in range(2):

        for i in range(50):

            pyautogui.doubleClick(1036, 1027) # ottaa blokit käteen

            pyautogui.moveTo(820,434) # farmauksen aloituspaikka (vasen yläkulma)
            pyautogui.mouseDown()

            for i in range(5):
                pyautogui.move(270, 0, duration = 1)
                pyautogui.move(-270, 60)
        
            pyautogui.moveTo(820,434) # farmauksen aloituspaikka (vasen yläkulma)
            pyautogui.mouseDown()

            pyautogui.keyDown("z") # ottaa nyrkin käteen
            pyautogui.keyUp("z")

            for i in range(2):
                pyautogui.move(300, 0, duration = 7)
                pyautogui.move(-300, 60)

            for i in range(2):
                pyautogui.move(110, 0, duration = 3)
                pyautogui.move(70, 0)
                pyautogui.move(110, 0, duration = 3)
                pyautogui.move(-300, 65)

            pyautogui.move(300, 0, duration = 7)

            #pyautogui.keyDown("w") #pomppaa niin saa lisää blokkekja otettua
            #pyautogui.keyUp("w")

            kierrosmittari += 1
            print(f"{kierrosmittari}. kierros")

        pyautogui.keyDown("e")
        pyautogui.keyUp("e")

def autofarm_uusi():
    kierrosmaara = input("Monellako lyönnillä farmaamasi blokki menee rikki? 3 tai 5 yleensä. ")
    pyautogui.hotkey("alt", "tab")

    pyautogui.click(1036, 1027) # ottaa blokit käteen

    pyautogui.mouseDown(830, 469)

    pyautogui.moveRel(255, 0, duration=1)
    pyautogui.moveTo(1080, 414, duration=0)
    pyautogui.moveRel(-255, 0, duration=1)
    pyautogui.moveTo(830, 469, duration=0)

    pyautogui.keyDown("z")
    pyautogui.keyUp("z")

    for i in range(20):
        for i in range(int(kierrosmaara)):
            pyautogui.moveRel(255, 0, duration=1)
            pyautogui.moveTo(1080, 414, duration=0.3)
            pyautogui.moveRel(-255, 0, duration=1)
            pyautogui.moveTo(830, 469, duration=0)
        pyautogui.keyDown("c")
        pyautogui.keyUp("c")
        pyautogui.moveRel(255, 0, duration=1)
        pyautogui.moveTo(1080, 414, duration=0)
        pyautogui.moveRel(-255, 0, duration=1)
        pyautogui.moveTo(830, 469, duration=0)
        pyautogui.keyDown("z")
        pyautogui.keyUp("z")
        


def hiirenpaikka():
    pyautogui.click(873, 1029)
    time.sleep(3)
    print(pyautogui.position())

def farminhakkaus():
    pyautogui.hotkey("alt", "tab")

    kierrosmaara = 0
    for i in range(5):

        if kierrosmaara % 2 == 0:
            nappain = "d" # liiku oikealle
            hiiripainallus = (1861, 662) # riko oikealta alhaalta kaksi blokkia
        else:
            nappain = "a" # liiku vasemmalle
            hiiripainallus = (85, 725) # riko vasemmalta alhaalta kaksi blokkia

        pyautogui.keyDown(nappain)
        pyautogui.keyDown("space")

        for i in range(1000):
            time.sleep(0.1)
            if lopetaKoodi == True:
                pyautogui.keyUp(nappain)
                pyautogui.keyUp("space")
                return

        pyautogui.keyUp(nappain)
        pyautogui.keyUp("space")

        pyautogui.moveTo(hiiripainallus)

        pyautogui.mouseDown()

        for i in range(20):
            time.sleep(0.1)
            if lopetaKoodi == True:
                pyautogui.mouseUp()
                return

        pyautogui.mouseUp()

        kierrosmaara += 1

        """"
        pyautogui.keyDown("a")
        pyautogui.keyDown("space")

        time.sleep(100)

        pyautogui.keyUp("a")
        pyautogui.keyUp("space")

        pyautogui.moveTo(85, 725)

        pyautogui.mouseDown()
        time.sleep(2)
        pyautogui.mouseUp()
        """

def istutus():
    pyautogui.hotkey("alt", "tab")
    pyautogui.click(1036, 1027) # ottaa siemenet käteen

    for i in range(5):
        pyautogui.moveTo(943, 537) # vie hiiren näytön keskelle
        pyautogui.mouseDown()

        pyautogui.keyDown("d")

        for i in range(150):
            time.sleep(0.1)
            if lopetaKoodi == True:
                pyautogui.keyUp("d")
                return
            
        pyautogui.keyUp("d")

        pyautogui.keyDown("a")

        for i in range(150):
                    time.sleep(0.1)
                    if lopetaKoodi == True:
                        pyautogui.keyUp("a")
                        return
               
        pyautogui.keyUp("a")

def kerays():
    pyautogui.hotkey("alt", "tab")
    pyautogui.keyDown("space")
    time.sleep(1)

    for i in range(7):
        for i in range(29):
            if lopetaKoodi == True:
                return
            pyautogui.keyDown("d")
            time.sleep(0.4)
            pyautogui.keyUp("d")
            time.sleep(0.4)

        for i in range(29):
            if lopetaKoodi == True:
                return
            pyautogui.keyDown("a")
            time.sleep(0.4)
            pyautogui.keyUp("a")
            time.sleep(0.5)

def farmin_lapijuoksu():
    pyautogui.hotkey("alt", "tab")
    time.sleep(1)

    for i in range(5):
        pyautogui.keyDown("d")

        for i in range(150):
            time.sleep(0.1)
            if lopetaKoodi == True:
                pyautogui.keyUp("d")
                return
            
        pyautogui.keyUp("d")

        pyautogui.keyDown("a")

        for i in range(150):
            time.sleep(0.1)
            if lopetaKoodi == True:
                pyautogui.keyUp("a")
                return
        
        pyautogui.keyUp("a")

def tyhjaamaa():

    '''
    nykyiset ongelmat
    - kuvan tarkistus joka välissä kestää kauan ja hidastaa prosessia tsek
    - vasempaa suuntaa ei ole tsekk
    - luolaan saattaa tippua tsek melkein
    - miten mennään yksi blokki alaspäin joka rivin lopussa tsek melkein
    - lisää laavan tarkistus joka rivin lopussa
    '''

    pyautogui.hotkey("alt", "tab")

    varivaihtoehdot = [
                    (74, 25, 9),
                    (230, 120, 12),
                    (252, 198, 22),
                    (245, 164, 18),
                    (155, 33, 0),
                    (74, 26, 9),
                    (119, 29, 3),
                    (224, 104, 10),
                    (197, 64, 15),
                    (255, 219, 72),
                    (82, 27, 7),
                    (137, 30, 1),
                    (149, 32, 1),
                    (255, 245, 64),
                    (120, 32, 0),

                    (58, 40, 18),
                    (42, 28, 13),
                    (23, 14, 7),
                    (28, 18, 9)
                ]

    screen_width, screen_height = pyautogui.size()
    
    etsittava_vari = (225, 34, 150)#pinkit pupun korvat  (255, 250, 174)kultainen partakoriste

    for i in range(20):

        if i%2 == 0:
            liikkumissuunta = "d"
            laavantarkistussuunta = 224, 0
        else:
            liikkumissuunta = "a"
            laavantarkistussuunta = -224, 0

        for i in range(40):

            kuva = pyautogui.screenshot()
            loytyi = False

            if i < 6 or i >34:
                for x in range(kuva.width):
                    for y in range(kuva.height):
                        if kuva.getpixel((x, y)) == etsittava_vari:
                            pyautogui.moveTo(x, y+150)
                            loytyi = True
                            break

                        if loytyi:
                            break
            else:
                pyautogui.moveTo(screen_width / 2, screen_height / 2)


            pyautogui.moveRel(0, 224) # hiiri menee yhden blokin alaspäin

            for i in range(2):
                pyautogui.moveRel(laavantarkistussuunta)
                for vari in varivaihtoehdot:
                    if pyautogui.pixelMatchesColor(*pyautogui.position(), vari, tolerance=20):
                        print("Laavaa löytyi")
                        for i in range(6):
                            pyautogui.mouseDown()
                            pyautogui.mouseUp()
                        pyautogui.keyDown("c")
                        pyautogui.keyUp("c")
                        pyautogui.mouseDown()
                        pyautogui.mouseUp()
                        break
                pyautogui.keyDown("z")
                pyautogui.keyUp("z")

            for i in range(20):
                pyautogui.keyDown("space")
                pyautogui.keyUp("space")

            for i in range(5):
                pyautogui.keyDown(liikkumissuunta)
                pyautogui.keyUp(liikkumissuunta)

        kuva = pyautogui.screenshot()
        loytyi = False
                    
        for x in range(kuva.width):
            for y in range(kuva.height):
                if kuva.getpixel((x, y)) == etsittava_vari:
                    pyautogui.moveTo(x, y+350)
                    loytyi = True
                    break
        
            if loytyi:
                break
        
        for i in range(5):
            pyautogui.mouseDown()
            pyautogui.mouseUp()

        pyautogui.moveRel(0, -224)

        for i in range(5):
            pyautogui.mouseDown()
            pyautogui.mouseUp()

def hiirikeskelle():
    print("10. Laita hiiri täsmälleen näytön keskelle")

    pyautogui.hotkey("alt", "tab")
            
    screen_width, screen_height = pyautogui.size()

    pyautogui.moveTo(screen_width / 2, screen_height / 2)

    time.sleep(3)

    for i in range(5):
        time.sleep(3)
        print(pyautogui.pixel(*pyautogui.position()))

    '''
    kuva = pyautogui.screenshot()
    etsittava_vari = (255, 250, 174)

    loytyi = False

    for x in range(kuva.width):
        for y in range(kuva.height):
            if kuva.getpixel((x, y)) == etsittava_vari:
                print("Väri löytyi kohdasta:", x, y)
                pyautogui.moveTo(x, y)
                loytyi = True
                break

            if loytyi:
                break
'''

if ehto == "1":
    kirjoitus()
elif ehto == "2":
    kavely()
elif ehto == "3":
    autofarm()
elif ehto == "4":
    hiirenpaikka()
elif ehto == "5":
    farminhakkaus()
elif ehto == "6":
    istutus()
elif ehto == "7":
    kerays()
elif ehto == "8":
    farmin_lapijuoksu()
elif ehto == "9":
    tyhjaamaa()
elif ehto == "10":
    hiirikeskelle()


# tee p poistu nappi mikä keskeyttää skriptin suorittamisen heti
# tee u uudelleensyntymisnappi mikä keskeyttää skriptin suorittamisen ja laittaa minut synytmään uudelleen
# laita printit kuntoon