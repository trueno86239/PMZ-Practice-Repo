import math

def distance(x1, y1, x2, y2): #Funkce pro výpočet vzdálenosti
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2) #Výpočet vzdálenosti pomocí pythagorovy věty

def circle_circumference(x1, y1, x2, y2): #Funkce pro výpočet obvodu kružnice
    radius = distance(x1, y1, x2, y2) #Výpočet poloměry pomocí vzdálenosti dvou bodů
    return 2*math.pi*radius #Výpočet obvodu pomocí vzorce 2*π*r

def rectangle_perimeter(x1, y1, x2, y2): #Funkce pro obvod pravoúhlého čtyřúhelníku
    width = abs(x2-x1) #Výpočet šířky
    height = abs(y2-y1) #Výpočet výšky
    return 2*(width+height) #Výppčet obvodu pomocí vzorce 2*(a+b)

x1 = float(input("Napište x souřadnici prvního bodu: "))
y1 = float(input("Napište y souřadnici prvního bodu: "))
x2 = float(input("Napište x souřadnici druhého bodu: "))
y2 = float(input("Napište y souřadnici druhého bodu: "))

pointDist = distance(x1, y1, x2, y2)
cirCircumference = circle_circumference(x1, y1, x2, y2)
rectPerimeter = rectangle_perimeter(x1, y1, x2, y2)

print(f"Vzdálenost bodů: {round(pointDist, 2)}")
print(f"Obvod kružnice: {round(cirCircumference, 2)}")
print(f"Obvod obdélníku: {round(rectPerimeter, 2)}")