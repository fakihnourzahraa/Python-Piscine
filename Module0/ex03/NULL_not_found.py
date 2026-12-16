def NULL_not_found(object: any) -> int:
    t = type(object)
    x = float('nan')
    Zero = 0
    Empty = ""
    Fake = False
    if object is None:
        print("Nothing: ", object, t)
    elif t == type(1.0) and object != object:
        print("Cheese :",object, t)
    elif t == type(0) and object == 0:
        print("Zero :",object, t)
    elif t == type("") and object == "":
        print("Empty :", t)
    elif t == type(True) and object == False:
        print("Fake :",object, t)
    elif t:
        print("Type not Found")
        return 1
    return 0