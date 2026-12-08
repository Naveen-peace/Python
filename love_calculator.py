# love calculator 
#before 
def calculate_love_score(name1,name2):
    combine_names = name1 + name2
    lower_names = combine_names.lower()
    
    t = lower_names.count("t")
    r = lower_names.count("r")
    u = lower_names.count("u")
    e = lower_names.count("e")
    
    first_digit = t + r + u + e
    
    l = lower_names.count("l")
    o = lower_names.count("o")
    v = lower_names.count("v")
    e = lower_names.count("e")
    
    second_digit = l + o + v + e
    
    
    score = int(str(first_digit) + str(second_digit))
    print(score)
    
calculate_love_score("Kanye West", "Kim Kardashian")

# improved code 
def calculate_love_score(name_1,name_2):
    combine_names = (name_1 + name_2).lower()
    
    first_digit = 0
    second_digit = 0

    for i in "true":
        first_digit = first_digit + combine_names.count(i)
    for i in "love":
        second_digit = second_digit + combine_names.count(i)
    
    
    final_score = str(first_digit) + str(second_digit)
    print(final_score)
    
calculate_love_score(name_1 = "Kanye West",name_2 = "Kim Kardashian")

# 2 improved
def calculate_love_score(name_1,name_2):
    combine_names = (name_1 + name_2).lower()
    
    first_digit = sum(combine_names.count(i) for i in "true")
    second_digit = sum(combine_names.count(i) for i in "love")
    
    final_score = str(first_digit) + str(second_digit)
    print(final_score)
    
calculate_love_score(name_1 = "Kanye West",name_2 = "Kim Kardashian")
