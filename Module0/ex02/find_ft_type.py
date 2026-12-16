def all_thing_is_obj(object: any) -> int:
    ft_list = []
    ft_tuple = ()
    ft_set = {1,}
    ft_dict = {"a" : "b"}
    t = type(object)
    if t is None:
        print("Type not found")
    else:
        if t == type(ft_list):
            print("List : ",t)
        elif t == type(ft_tuple):
            print("Tuple : ",t)
        elif t == type(ft_set):
            print("Set : ",t)
        elif t == type(ft_dict):
            print("Dict : ",t)
        elif t == type("str"):
            print(f"{object} is in the kitchen: {t}")
        elif t:
            print("Type not found")
    return 42



