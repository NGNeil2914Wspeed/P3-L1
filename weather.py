def weather(celsius):
    if (celsius < 0):
        print ("Its really cold out!")
    elif (celsius <= 0):
        print ("Its pretty cold outside")
    elif (celsius <= 10):
        print ("It is pretty chilly outside")
    elif (celsius <= 15):
        print ("It is cool outside")
    elif (celsius <= 20):
        print ("It is nice outside")
    elif (celsius <= 25):
        print ("It is nice and warm outside")
    elif (celsius <= 30):
        print ("It is warm outside")
    else:
        print ("It is pretty hot outside")

weather(int(input("How many degrees celsius is it outside? ")))