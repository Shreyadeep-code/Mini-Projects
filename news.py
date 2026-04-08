# fake news headline generator
import random
names= ['Sharuk','Salman','amir','modi','virat','Raghu']
actions= ['is Riding','is eating','is walking','was barking']
places_or_things= ['near gate ','at the roof','in goa','in pool','food','during IPL']

while True:
    choose = input("Do you want to see the head lines or quit press q : ")

    if choose in ['yes','y']:
        print("BREAKING NEWS - "+random.choice(names)+" "+random.choice(actions)+" "+random.choice(places_or_things))
    elif choose=='q':
        print("Thank you!")
        break
