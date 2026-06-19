x = [1,2,3,4]
print(x[:2])

#q2

x = [[]] * 2
x[0].append(1)
print(x)

#Q3
a = 17
b = 5
print(a / b)
print(a // b)
print(a % b)

#Q3

#marks = "95"

#total = marks + 5
#print(total)
#this will give typeError because you can't add a str and an int

#Q4 rikshaw equal fare calculator

total_fare = 247
person1 = "Aarav"
person2 = "Priya"
person3 ="Rohan"

n = 3 #n= number of persons
# to compute fair per person

fare_per_person = total_fare // n
exact_share = total_fare // n
remainder = total_fare % n
exact_fare_for_Rahul = exact_share
exact_fare_for_Priya = exact_share
exact_fare_for_Rohan = exact_share + remainder

print(f"The total fare is",{total_fare})
print(f"Exact fare for Rahul is",{exact_fare_for_Rahul})
print(f"Exact fare for Priya",{exact_fare_for_Priya})
print(f"Exact fare for Rohan",{exact_fare_for_Rohan})

#Q1
pnr = "IRCTC2024"
code = pnr[5:9]
print(code)

#Q3

print(f"Rs {199.5: .2f}")
print(len("UPI"))
str[0] = "X"
print("str[]")
name = "AVIRAL"
print("{name}")

#q4

Payer = "  aarav sharma  "
amount = 2499
print(f"Paid Rs {amount:.2f} by {Payer.strip().upper()}")

#q5
title = "   Python Power Up  "
print(f"{title.strip().lower().replace(" ","-")}")

#q6
order_id = "SWIGGY7788"
length = len("SWIGGY7788")
last_4 = order_id[6:10]
print(f"length: {length} \n last 4:{last_4}")
 
  
name = "AVIRAL"
print(len[name])

#q7

x = 7
if x > 10:
    print("Big")
elif x > 5:
    print("medium")
elif x > 3:
    print("small")
else:
    print("tiny")
    

#q8

age = 20
has_id = not True
print(age >= 18 and  has_id)

#q9
marks = 72
if marks > 75:
    print("GRADE: A")
elif 60 <= marks < 75:
    print("GRADE: B")
elif 40 <= marks < 60:
    print("GRADE: C")
else:
    print("GRADE: F")
    
#q10

attendance = 82  # percent
cgpa = 8.5       # out of 10 
fee_paid = True  #has the student paid this term's fee?

if fee_paid == True:
    if attendance >= 75 and cgpa > 8.0:
        print("Scholarship: Yes")
    else:
        print("Scholarship: No")
else:
    print("Scholarship: No")
    

#q11
days_late = 9

if days_late <= 7:
    fine = days_late*2
    print(f"Fine: Rs{fine}")
elif days_late >= 8:
    fine = days_late*5
    print(f"Fine: Rs {fine}")

    
#q12(looping)
for i in range(0, 6, 2):
    print(i)
    
#q13
total = 0
for n in range(1, 8):
    if n == 5:
        break
    total = total + n
print(total)

#q14

count = 5

while count >= 1:
    print(f"{count}")
    count -=1
print("Liftoff")

#q15
total = 0
big_payment = 0
for amount in (120,750,300,500,90,1200):
    if amount >= 500:
        big_payment += 1
        total = total + amount 
    else:
        total = total + amount 
print(f"Total: Rs {total}\n Big payments: {big_payment}")

#q16(argument and def functions)
def add_gst(price):
    gst = price * 0.18      # local variable
    return price + gst

total = add_gst(100)
print("Total: Rs", total)
    
#q17
def greet(name, greeting="Namaste"):
    return greeting + ", " + name

print(greet("Aarav"))
print(greet("Priya", "Hello"))

#q18
def make_total(a, b):
    sum_value = a + b
    return sum_value

result = make_total(10, 20)
print(result)
#q19

def area_of_rectangle(lenght,width):
    return print(f"Area: {lenght*width}")
print(area_of_rectangle(8,5))

#q20
def final_price(amount, discount_percent=10):
    amount = float(amount)
    discount_percent = float(discount_percent)
    
    return amount - (amount * discount_percent / 100)

# First call: uses default 10% discount
print("First: Rs", final_price(1000))

# Second call: overrides discount to 25%
print("Second: Rs", final_price(1000, 25))

#q21

def sum_to(n):
    total = 0
    for i in range(1,n+1):
      total += i
    return total 
print("sum is",sum_to(5))

#q22
marks = [40,55,55,90]
unique = set(marks)
print(len(unique))
      
#Q23
def count_words(sentence):
    words = sentence.split(" ")
    word_count={}
    for word in words:
        word_count[word]= word_count.get(word,0)+1
    return word_count

text = "upi upi cash card upi cash"
print(count_words(text))
        
#Q24
bills = {
    "Aarav": [60, 75, 60],
    "Priya": [80, 80],
    "Rohan": [50, 90, 70, 40],
}

for student, bill_list in bills.items():
    total_bill = sum(bill_list)
    print(student, "Rs", total_bill)  
    
    
#Q25
def common_subjects(a, b):
    
    set_a = set(a)
    set_b = set(b)
    
    overlap = set_a & set_b
    return sorted(list(overlap))

ravi = ["python", "dbms", "maths", "python"]
sneha = ["maths", "python", "os"]

result = common_subjects(ravi, sneha)
print(result)

