names_friends=("justice",30,"jene",30,"glory",40)
* kingpin,others=names_friends
print(kingpin,type(kingpin))
print(others,type(others))
names_friends= list(names_friends)
print(names_friends ,type(names_friends))
names_friends.append("yusuf")
print(names_friends)
#names_friends =tuple(names_friends)
print(names_friends)
names_friends[0]= "williams"

print(names_friends)
names_friends[0],names_friends[-1] = names_friends[-1],names_friends[0]
print(names_friends)

