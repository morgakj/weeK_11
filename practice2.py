scores ={"Alice":[80,90], "Bob":[70,85],"charlie":[95]}
execute=True
exit=False
while execute:
    user_input =input("enter your name\n")
    if user_input.lower()=="exit":
        print("Good bye")
        execute=False
    else:
        user_score = int(input(f"enter your score for{user_input}:\n"))
        if user_input in scores:
            scores[user_input].append(user_score)
            execute=False
        else:
            scores.update({user_input:[user_score]})
            execute=False
        print(scores)
name={"justice":[40]}
name.update({"justice":[30]})
name["justice"].append(20)
print(name)
