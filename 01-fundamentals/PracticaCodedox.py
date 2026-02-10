menu=['🍔 Cheeseburger','🍟 Fries','🥤 Soda','🍦 Ice Cream','🍪 Cookie']

def get_item(i):
    x=0
    for x in range(x,len(menu)):
        option=menu[i-1]
    return option

def welcome():
  print('Welcome to Sonnyboy\'s Diner!')
  print('Here\'s the menu:')
  print('1. 🍔 Cheeseburger')
  print('2. 🍟 Fries')
  print('3. 🥤 Soda')
  print('4. 🍦 Ice Cream')
  print('5. 🍪 Cookie')
welcome()
x=int(input("Que gustas ordenar?: "))
print(get_item(x))


    