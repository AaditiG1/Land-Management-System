

def invoiceForRent(name,  land_id , phone_num , time , anna, final):
    print("It is the rent invoice")
    print("\n")
    print("Name of customer:", name)
    print("\n")
    print("Land Id:", land_id)
    print("\n")
    print("Phone number:", phone_num)
    print("\n")
    print("Rent time period:", time)
    print("\n")
    print("Anna Details:", anna)
    print("\n")
    print("Total rent:", final)

    components = "Name: " + name + "\n" + "Land number: " + str(land_id) + "\n" + "Phone number: " + str(phone_num) + "\n" + "Anna details " + str(anna) + "\n" + "Rent land duration:" + str(time) + "\n" + "Total cost: " + str(final) + "\n"
    with open("invoiceForRent.txt", "a") as file:
        file.write(components)
        
def invoiceForReturn(name, phone, land_id, time, anna ,  final):
    print("This is my return invoice")
    print("\n")
    print("Name of customer:", name)
    print("\n")
    print("Phone Number:", phone)
    print("\n")
    print("Land number:", land_id)
    print("\n")
    print("Anna detail:", anna)
    print("\n")
    print("Rent time:", time)
    print("\n")
    print("Total cost:", final)
    print("\n")

    invoice_Returned = "Name: " + name + "\n" + "Phone: " + str(phone) + "\n" + "Land number: " + str(land_id) + "\n" + "Anna you want: " + str(anna) + "\n" + "Duration:" + str(time) + "\n" + "Total cost: " + str(final)
    + "\n"

    with open("invoice_return.txt", "w") as file:
        file.write(invoice_Returned)
