acronym=['LOL','ROFL','IDK']
Valuelist=['Laughing Out Loud','Rolling On Floor Laughing','I Don\'t Know']
acronymDict={acronym[i]:Valuelist[i] for i in range(len(acronym))}  
print(acronymDict)

menu=[['Pizza', 10.99], ['Burger', 8.99], ['Salad', 6.99],
      ['Pasta', 12.99], ['Soda', 1.99]]
menuDict={item[0]:item[1] for item in menu}
print(menuDict) 


menus={'breakfast':['Pancakes','Omelette','French Toast'],
       'lunch':['Burger', 'Salad','Pasta'],
       'dinner':['Steak', 'Salmon', 'Chicken']}   
menuDict={meal:items for meal, items in menus.items()}  
print(menuDict) 