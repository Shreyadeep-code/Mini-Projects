def km_to_miles(km) :
     return km * 0.621371
def miles_to_km(miles):
    return miles/0.612371
def celsi_to_faren(celsi):
    return (celsi*9/5)+ 32
def faren_to_celsi(faren):
    return (faren - 32)*5/9

print("🌍 Unit Converter")
while True :
    
    print("1.Kilometer to miles")
    print("2.Miles to kilometers")
    print("3.Celcius to Farenheit")
    print("4.Fareheit to Celcius")

    choice = input("enter your choice (1-4) : ")
    try :
        if choice =='1':
            km =float(input("enter the kilometers : "))
            print(f"{km} km = {km_to_miles(km):.2f} miles")
        elif choice == '2':
            miles = float(input("enter the miles : "))
            print(f"{miles} miles = {miles_to_km(miles):.2f} km")
        elif choice == '3':
            celsi = float(input("enter the celcius : "))
            print(f"{celsi} C = {celsi_to_faren(celsi) :.2f} F")
        elif choice == '4':
            faren =float(input("enter the frenheit : "))
            print(f"{faren} F = {faren_to_celsi(faren)}")
        elif choice == 'x':
            print("Good bye!")
            break
        else :
            print("❌ Invalid Choice")
    except ValueError :
        print("❌ Please enter a valid number.")
    print("\n----------------------------------------------------------------------------------------------")
        