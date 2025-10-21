def print_models(unprinted, completed):
    while unprinted:
        val = unprinted.pop()
        print('printing: ' + val)
        completed.append(val)
    return completed

def show_completed_models(list):
    for val in list:
        print(val)

unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']  
completed_models = [] 

print_models(unprinted_designs[:], completed_models)  
show_completed_models(completed_models) 