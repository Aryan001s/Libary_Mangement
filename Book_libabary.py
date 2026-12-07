def for_menu ():
   print(' Main Menu Enter the id to get the infromation of book ')
   print()
   print(101 ,':','Python Crash Course')
   print(102,':','Data Science from Scratch')
   print(103,':','A Modern Approach')
   print(104,':','Atomic Habits')

def start_end():
    a=int(input('Enter the book id '))
    if a == 101:
        print('The Book name is Python Crash Course' )
        print('Author: Eric Matthes', ' \n ''Genre: Programming' , ' \n ','Price: ₹599',' \n ','Launch Date: 01 January 2015') 
    elif a == 102:
        print('The Book name is Data Science from Scratch' )
        print('Author: Joel Grus ', ' \n ''Genre: Data Science' , ' \n ','Price: 699',' \n ','Launch Date: 01 April 2015')
    elif a == 103:
     print('The Book name is A Modern Approach' )
     print('Author: Stuart Russell and Peter Norvig ', ' \n ''Genre: Artificial Intelligence' , ' \n ','Price: 899',' \n ','Launch Date:01 December 1994')
    elif a == 104:
     print('The Book name is Atomic Habits')
     print('Author: James Clear ', ' \n ''Genre: Self-Help' , ' \n ','Price: 399',' \n ','Launch Date:16 October 2018')
    else:
     print('The book is not updated it')


def exit_fun():
   print('Thank you 🙏')


for_menu()  # 1

start_end() # 2


print(201,':','For Menu')
print(202,':','For End')

q=int(input("Enter the id which you want to prodece"))
if (q==201):
   start_end()
elif (q==202):
   exit_fun()
