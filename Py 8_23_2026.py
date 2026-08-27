#questin 1
my_list = [45, 12, 68, 9, 11]

for value in my_list:
    if value % 2 == 0:
        print("Even:", value)
    else:
        print("Odd", value)
# question 2
        my_list = [12, 33, -2, 11, -4]
        for i in my_list:
            if i < 0:
                print("neg:", i)
            else:
                print("positive:", i)

#Question 3
for i in range(1,21):
    if i % 2 ==0:
        print("even:", i)
    else:
        print("odd:",i)
#question 4
my_list = [45,12,68,9,11]
total = 0
for value in my_list:
    total = total+value
    #total += value
    print("sum:", total)
#Question 5
count_odd = 0
count_even = 0
my_list = [45, 12,68,9,11]
for value in my_list:
    if value % 2 == 0:
        count_even+=1
    else:
        count_odd+=1
        print(f"count odd:{count_odd},count Even:{count_even}")

# question 6
my_list = [45,12,68,9,11]
temp = my_list [0]
for i in my_list:
    if i > temp:
        temp = i 
        print("Largest:", temp)

#question 7
n = 5
for i in range (1,11):
    print(f"{n} X {i} = {n*i}")

#question 8
my_list = [45,12,60,9,11]
odd_list = []
even_list = []
for i in my_list:
    if i % 2 == 0:
        even_list.append (i)
        print('odd list:', odd_list)
        print('Even List:', even_list)
    

