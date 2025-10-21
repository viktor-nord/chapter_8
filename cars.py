def make_car(manufacturer, model, **data):
    data['manufacturer'] = manufacturer
    data['model'] = model
    return data

car_1 = make_car('subaru', 'outback', color='blue', tow_package=True) 
car_2 = make_car('bmw', 'classic', color='red', tow_package=False)
car_3 = make_car('audi', 'sj406', price=1337) 

print(car_1)
print(car_2)
print(car_3)