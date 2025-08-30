'''scores ={"Alice":[80,90], "Bob":[70,85],"charlie":[95]}

execute= True
exit =False
while execute:
    user_input = input("enter your name\n")
    if user_input.lower()==False:
        print("good bye")
        execute = False
    else:
        user_score = int(input(f"enter score for{user_input}:\n"))
        if user_input in scores:
            scores[user_input].append(user_score)
            execute =False
        else:
            scores.update({user_input:[user_score]})
        execute =False
print(scores)

'''
laptop={
        "just":{},
        "jibrin":{}
        }


just=jibrin=laptop
laptop["just"].update({"sugar":233})
print(laptop["just"])
laptop["jibrin"].update({"yam":290})
print(laptop["jibrin"])
print(laptop)

cart=justice=jibrin={}
cart.update({"cocacola":400})
justice.update({"apple":300})
jibrin.update({"sugar":200})
print(jibrin)

cart = {}
godiya = cart.copy()
daniella = cart.copy()
daniella.update({"shoes":2})
godiya.update({"watch":1})
#daniella.popitem()
summary_cart =cart
print(godiya)
print(daniella)
print(godiya == daniella) # should return true
print(summary_cart)
print(cart)
