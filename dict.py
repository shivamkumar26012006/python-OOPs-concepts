dictionary = { "name": "shivam" , "roll": 90 , "subject": "[physics,chemistry,maths]" , "marks": {"physics":  80 , "chemistry": 86 , "maths": 94} }
print(dictionary.keys())
print(dictionary.values())
print(dictionary.items())
print(dictionary.get("marks"))
dictionary.update({"subject": ["physics","maths","biology"]})
print(dictionary["marks"])
def get_max_keyvalue(var_dict):
 max_key = None
 max_value = -1
 for k,v in var_dict.items():
    if v > max_value:
        max_value = v
        max_key = k
 return max_key,max_value
store = get_max_keyvalue(dictionary["marks"])
print(store)
def rev_key_val_pair(var_dict):
     rev_dict = {}
     for k,v in var_dict.items():
       rev_dict[v] = k
     return rev_dict
dict = rev_key_val_pair(dictionary["marks"])
print(dict)

    

