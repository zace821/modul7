import os
os.system("cls")
#ordbook = datatyp
#upgift 1
#car = {
#    "brand": "Honda",
#    "model": "Civic",
#    "produktions_year": "2025",
#    "horsepower":"135 kW"
#}
#print(car["brand"])
#print(car["model"])
#print(car["produktions_year"])
#print(car["horsepower"])

cars = [
        {

            "brand": "Honda",
            
            "model": "Civic",
            "produktions_year": "2025",
            "horsepower":"135 "
        },
        {
            "brand": "Råst_låda",
            "model": "Bajs",
            "produktions_year": "någon gång vid 80-talet",
            "horsepower":"Runt 10"
        }

    ]


while True:
    
    for car in cars:
        print(f'Märke: {car["brand"]}\nModel: {car["model"]}\nProductions år: {car["produktions_year"]}\nHästkrafter: {car["horsepower"]}\n\n')
    add_car = input("vill du lägga till en bil? j/ja n/nej: ").lower()
    if add_car == "j" or add_car =="ja":
        new_brand = input("ange märket på bilen: ")
        new_model = input("ange modelen på bilen: ")
        new_produktion_year = input("ange produktions året på bilen: ") 
        new_horsepower = input("ange antalet hästkrafter bilen har: ") 
        new_car = {
            "brand": new_brand,
            "model": new_model,
            "produktions_year": new_produktion_year,
            "horsepower": new_horsepower
        }
        cars.append(new_car)
        print(f'{new_car["brand"]} har lags till\n')

    substract_car = input("Vill du ta bort en bill? j/ja nej/nej: ").lower()
    if substract_car == "j" or substract_car == "ja":
        try:
            what_car_substract = int(input("vilken bill vill du ta bort? 1 2 3...osv: "))
            cars.pop(what_car_substract-1) 
        except:
            print("Gick inte då måste välja en bil från listan!!!")
    
    
    change_car_choice = input("Vill du ändra på någon bill? j/ja n/nej: ").lower()
    if change_car_choice == "j" or change_car_choice == "ja":
        try:
            nr = int(input("vilken bil i listan vill du ändra? 1 2 3...osv: "))
            car_to_edit = cars[nr - 1]
        except:
            print("Gick inte då måste välja en bil från listan!!!")

        car_to_edit["brand"] = input("Ange det nya märket på bilen: ")
        car_to_edit["model"] = input("Ange den nya modelen på bilen: ")
        car_to_edit["produktions_year"] = input("Ange produktions året på den nya bilen: ")
        car_to_edit["horsepower"] = input("Ange antalet hästkrafter på den nya bilen: ")
        print(f'Bilen är updaterad =)')

    stop_program = input("Vill du stänga ner prgoramet? j/ja n/nej: ").lower()
    if stop_program == "j" or stop_program == "ja":
        print(f'OK bryr mig inte äns =(')
        break
    else:
        os.system("cls")
    