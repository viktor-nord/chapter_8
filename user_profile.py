def build_profile(name, *data):
    print('name: ' + name)
    print('data')
    print(data)

def build_profile2(name, **data):
    print('name: ' + name)
    print('data')
    print(data)

build_profile('viktor', 'adam', 'markus')
build_profile2('viktor', name2 = 'adam', name3 = 'markus')