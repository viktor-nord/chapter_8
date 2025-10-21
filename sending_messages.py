messages = ['hej', 'hello', 'bonjour', 'konitchwa']
sent_messages = []

def show_messages(list):
    for val in list:
        print(val)

def send_message(messages, sent_messages):
    while messages:
        val = messages.pop()
        print(val)
        sent_messages.append(val)
    return sent_messages

#result = send_message(messages, sent_messages)
#print(result)

send_message(messages[:], sent_messages)
print('prev: ')
print(messages)
print('new: ')
print(messages)
print(sent_messages)