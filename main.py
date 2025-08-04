import read
import write
import operation



print("'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''")
print("\t \t \t \t  Welcome to Land Management System")
print ("\t \t \t \t \t Godawari, lalitpur")
print ("\t \t \t \t \t Phone no: 9876767676")
print("'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''")
print("=========================== Hello and Welcome to the system =============================================")
print("\n")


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


#main
continue_ = True
while continue_:
    print("\n  Enter 1 to Rent the Land .")
    print("\t  Enter 2 to Return land .")
    print("\t  Enter 3 to exit from system.")
    print("\n")
    options = True
    while options:
        try:
            in_ = int(input("\t Enter your option: "))
            print("\n")
            options= False
        except:
            print("\n")
            print("\t Option provided is invalid. Provide valid options.")
            print("\n")
    if in_ == 1:
        rentLand()
    elif in_ == 2:
        landreturn(kitta)
    elif in_ == 3:
        continue_ = False
        print("Exiting system...")
    else:
        print("\t Select valid option to proceed.")
        print("\n")

time = int(input("\t Enter the rent time period: "))
print("\n")
