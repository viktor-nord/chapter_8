def print_models(unprinted, completed):
    while unprinted:
        val = unprinted.pop()
        print('printing: ' + val)
        completed.append(val)
    return completed

def show_completed_models(list):
    for val in list:
        print(val)

