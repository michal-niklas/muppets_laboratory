def wrapper():
    """
    Updated by B4B 09/2019:

    Only the code of the knock function is visible from the user (via inspect).
    The wrapper is deleted from the scope after use, but allow to share states
    between functions without the user able to see them evidently.

    I suppressed the random variable name to update silently the __dict__ of
    the knock function. Untrackable for the user.
    """

    lineCountVar = 0

    def openDoor():
        knock.__dict__['SuCcEsS'] = True
        print('')
        print('Groan. That\'s the worst "knock knock" joke I\'ve ever heard.')
        print('Oh well, I suppose you\'d better come in.')
        print('Welcome to the annual meeting of the Knock Knock Joke Society.')

    def lineCount():
        nonlocal lineCountVar
        lineCountVar+=1
        if lineCountVar == 1:
            print('"Harry."')
            print('Harry who?')
        elif lineCountVar == 2:
            print('"Harry up and open the door, it\'s cold out here!"')
        return lineCountVar

    def deliverLine():
        if (lineCount() == 2): openDoor()
        return deliverLine;


    def knock(arg=None):
        if arg==knock:
            print('"Knock knock."')
            print('Who\'s there?')
            return deliverLine
    return knock

knock=wrapper()
del wrapper

knock(knock)()()

