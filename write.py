
def rentLand():
    kitta = infoRent()
    print("\n")
    final = 0

    while True:
        contin = False
        for land in kitta:
            if land[-1] == " Land Available":
                contin = True
                break
        if not contin :
            print("Land not available")
            break

        name = input("\t  Enter customer name: ")
        print("\n")
        if name.lower() == "exit":
            break
        while True:
            try:
                phone_num = int(input("\t Provide your phone no: "))
                print("\n")
                break
            except:
                print("\t no valid data. Enter again")

        land_id = int(input("Enter the kitta no you want to rent: "))
        print("\n")
        for i in range(len(kitta)):
            if int(kitta[i][0]) == land_id and kitta[i][-1] == "Available":
                print("\t We have", int(kitta[i][0]), "available of", int(kitta[i][3]), "anna")
                print("\n")
                anna = int(input("\t Enter anna you want: "))
                print("\n")
                if anna == int(kitta[i][3]):
                    time = int(input("Enter a month to rent land: "))
                    print("\n")
                    final += time * int(kitta[i][4])
                    kitta[i][-1] = "Not Available"  
                    print("\t Total cost is:", final)
                    print("\n")
                    break
                else:
                    print("anna invalid")
                    break

        invoiceForRent(name, land_id, phone_num , time, anna, final)
        
       #for printing in txt file
        with open("land.txt", "w") as file: 
            for land in kitta:
                file.write(','.join(land) + '\n')

        print("\tLand rented successfully.")
        print("\n")
        return kitta

def landreturn(kitta):
    final = 0
    land_id = int(input("\t Enter the kitta no you want to return: "))
    time = int(input(" Enter time period after you returned a land: "))
              
    print("\n")
    landreturn = None
    for land in kitta:
        if int(land[0]) == land_id and land[-1] == "Land Not Available":
            landreturn = land
            land[-1] = "Land Available"
            break

    if landreturn:
        print("\t", land_id, " is returned by the customer")
        name = input(" Enter customer name: ")
        phone_num = int(input(" Enter phone number: "))
        anna = int(landreturn[3])
        time_rent = int(input("Enter the time period you rented a land: "))
        
        final += time * int(landreturn[4])
        with open("land.txt", "w") as file:
            for land in kitta:
                file.write(','.join(land) + '\n')

        invoiceForReturn(name,land_id , phone_num , time, anna, final)
    else:
        print("\t", land_id, " is not rented")

