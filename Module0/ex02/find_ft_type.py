def all_thing_is_obj(object: any) -> int:
    t = type(object)
    if t is None:
        print("Type not found")
    else:
        print(t)
    return 42



