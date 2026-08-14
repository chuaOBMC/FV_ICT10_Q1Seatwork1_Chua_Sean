# Seatwork 1
from pyscript import display, document


fullname = 'Sean Aldrich A Chua'  # string
age1 = 14  # integer
height14 = 165 # integer
travel_list = ['Rome', 'New Zealand', 'Switzerland']  # list
student_type = False  # boolean
dictionary = {'color':'green','car_brand':'toyota','shoe_size':'9.5','best_friend':'Jesus'}  # Dictionary
Fruit1 = set(['Mango','Banana','Watermelon','Avocado','Orange'])  # Set
Days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  # Tuple


display(f'Hello! my name is {fullname} <br><br> I am {age1} years old <br><br> I am {height14} cm <br><br> I want to go to {travel_list} <br><br> I am {student_type} <br><br> Fun facts about me: {dictionary} <br><br> My favorite fruits are {Fruit1} <br><br> I hate {Days}', target='result')
document.getElementById('result').innerHTML = f'Hello! my name is <i> {fullname} </i> <br><br> I am {age1} years old <br><br> I am {height14} cm <br><br> I want to go to {travel_list} <br><br> I am {student_type} <br><br> Fun facts about me: {dictionary} <br><br> My favorite fruits are {Fruit1} <br><br> I hate {Days}'