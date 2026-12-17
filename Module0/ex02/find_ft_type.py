def all_thing_is_obj(object: any) -> int:
    t = type(object)
    if t is None:
        print("Type not found")
    else:
        if t is type(list):
            print("List : ",t)
        elif t is type(tuple):
            print("Tuple : ",t)
        elif t is type(set):
            print("Set : ",t)
        elif t is type(dict):
            print("Dict : ",t)
        elif t is type(str):
            print(f"{object} is in the kitchen: {t}")
        elif t:
            print("Type not found")
    return 42



