print("Hello World")

# String Functions
print("Hello World".capitalize()) # First word in para starts with capital
print("Hello World".lower()) # Everything is lower
print("Hello World".upper()) # Everything is upper
print("Hello World".swapcase()) # Capital - Small and small - capital
print("hello world".title()) # All Words Start With Capital

# String Functions
print("Hello World".count("ll")) # counts the part in string
print("banana".count("an",1,1)) # starts with 1 and ends with 4
print("Hello World".find("r")) # gives index
print("Hello World".find("l")) # takes the first in repeats
print("MAHARATHI".find("m")) # gives negative if doesn't exist
print("maharathi".find("a",1,8)) # start and end points are used
print("Hello World".index("r")) # gives index
print("Hello World".index("l")) # takes the first in repeats
# print("MAHARATHI".index("m")) # gives error if doesn't exist
print("maharathi".index("a",3,8)) # start and end points are used
print("ravindra".startswith("ra")) # returns boolean
print("king".startswith("ra",2,5)) # start and end points are used
print("ravindra".endswith("ra")) # returns boolean
print("king".endswith("ra",2,5)) # start and end points are used

# String Functions
print("Sruthi333".isalnum()) # return true
print("Hello World".isalnum()) # return false
print("Hello".isalnum()) # return true
print("Hello ".isalpha()) # False because space
print("Hello".isalpha()) # True
print("333".isdigit()) # True
print("Hello333".isdigit()) # False alpha
print("78.56".isdigit()) # False because .
print("-78".isdigit()) # False
print("78²".isdigit()) # True in superscript
print("781²1".isnumeric()) # similar to digit

# String Functions
print("Sruthi333".isupper()) # return false
print("hello world3545".islower()) # return true

# String Functions
print("              Hello                      World                    ".strip()) # removes start and end spaces
print("XXXHHHHHHHHHHHello WorldHHHHHHH".strip("XH")) # only start and end will be removed in betwen not removed
print("Raja".lstrip("Ra")) # Removes complete string left only
print("Sruthi Akkkkkka".rstrip("ka")) # Removes complete string right only
print("Sruthi Akkkkkka".lstrip("rutS")) # Still removes Srut in left counts character individually
print("Maharathi".center(30,"x")) # center
print("Maharathi".center(30)) # center default space
print("Hello World".split()) # split return list always
print("v,arma".split(",",0)) # still won't split
print("v,arma".split(",",5)) # still 1 split only
today = 'Saturday'
another_day = today.replace("Saturday", "Wednes")
another_day
print("Radha".replace("a","e",1)) # Replace a with e only once

# Lists
a=[90,85,49,28,73,11,8]
a.append(45) # adds element in last
# a.append(68,54,81) # error append adds only 1
a.insert(0,57) # insert in index place
a.extend([92,34,56,18]) # can add mutliple elements to list
a.remove(11) # removes specific 1 element
a.pop() # removes last or specify index
a.pop(4) # removes 5th element
# a.clear() # clear all items and list will empty
print(a.count(85)) # counts the number of times the element present
print(a.index(73)) # gives index of element
# a.sort() # sort the list in asc order
# a.sort(reverse=True) # sort the list in desc
# we can use key like length we can sort
print(a.copy()) # copy the list
a.reverse() # reverse the list
a


# Tuples
a=(90,34,67,28)
print(a.count(34)) # counts the no of times the element occurs
print(a.index(28)) # return index of the element
a.index(90,0,2) # start and end

# Dictionaries Mapping
per = {"nm":"Jemi", 'age':26, 'role':"batter", 'num':5}
print(per.get("nm")) # enter key return value
print(per.get("position","unknown")) # default case
print(per.get("club")) # return None
print(per.keys()) # return keys
print(per.values()) # return values
per.update({"State":"Bombay"}) # adds the last item
per.update({"nm":"jemimah"}) # updates the value
# print(per.pop("num")) # removes the item
print(per.pop("nim","pi")) # default case
print(per.items()) # return dictionary
print(per.popitem()) # removes the last item in dict LIFO
print(per.setdefault("nm")) # return same as get
print(per.setdefault("bat","MRF")) # similar to get but in default case it adds item to dictionary
print(per.copy()) # copies the dictionary
# print(per.clear()) # clears the dictionary
print(per.fromkeys("er",56)) # multiple keys with same value
print(per.fromkeys([34,56,57],56)) # multiple keys with same value
print(per)

# Sets Built-in
s={34,67.7,"Raju",67,89}
s.add("Hello") # adds 1 element in set set are unordered
s.update({13}) # adds one or more elements
s.update([34,56,78,23,10],[63,92,11,17,51]) # Another example both li
s.remove(34) # removes the specific element
s.discard("Hi") # similar to remove but doesn't throw an error
s.pop() # removes any element not specific if set is empty throws an error
z = s.copy() # copies the set
# s.clear() # clears the entire set
print(s)
print(z)
a={34,67,35}
b={46,73,35}
print(a.union(b)) # union of and b
print(a|b) # union symbol
print(a.union({9},[67,46])) # union dynamic way
print(a.intersection(b)) # intersection
print(a&b) # intersection symbol
print(a.difference(b)) # difference means in a and not in b
print(b.difference(a)) # difference means in b and not in a
print(a.symmetric_difference(b)) # symmetric difference which is except intersection
print(a^b) # symmetric difference symbol
# a={1,2,3}
# b={1,2,3}
print(a.isdisjoint(b)) # none of the element must match then it returns true if one matches it gives false
print(a.issubset(b)) # subset a in b
print(a.issuperset(b)) # superset b in a