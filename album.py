def make_album(artist, title, number_of_songs=0):
    returnValue = {'artist': artist, 'title': title}
    if number_of_songs:
        returnValue['number_of_songs'] = number_of_songs
    return returnValue

al1 = make_album('kendrik', 'pimp a butterfly')
al2 = make_album('outkast', 'aquemini', 5)
al3 = make_album('linking park', 'numb', 0)

while True:
    print('q to quit')
    artist = input('Enter artist: ')
    title = input('Enter title: ')
    number_of_songs = input('Enter number of songs you know: ')
    if artist == 'q' or title == 'q' or number_of_songs == 'q':
        break
    result = make_album(artist, title, number_of_songs)
    print(result)