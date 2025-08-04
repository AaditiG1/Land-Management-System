def infoRent():
    data = open("land_system.txt", "r")
    lines = data.readlines()
    a = []
    for line in lines:
        a.append(line.replace("\n", "").split(","))
    data.close()
    print("""--------------------------------------------------------------------------------------------------------------
     Kitta No      City/District Name         Direction        Anna              Price        Availability Status
---------------------------------------------------------------------------------------------------------------------""")
    for i in range(len(a)):
        print("\t", a[i][0], "\t\t", a[i][1], "\t\t", a[i][2], "\t\t", a[i][3], "\t\t", a[i][4], "\t\t", a[i][5], "\t\t")
    return a


