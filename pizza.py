def make_pizza(size, *toppings):
    print(f'a {size} pizza with: ')
    for topping in toppings:
        print('-' + topping)

make_pizza('m')
make_pizza('l','ham','cheese')