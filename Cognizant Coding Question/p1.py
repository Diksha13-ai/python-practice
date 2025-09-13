#  Problem Statement – Vohra went to a movie with his friends in a Wave theatre and during  break time he bought
#  pizzas, puffs and cool drinks. Consider   the following prices : 
# Rs.100/pizza
#  Rs.20/puffs
#  Rs.10/cooldrink
#  Generate a bill for What Vohra has bought.


#  Sample Input 1:
#  Enter the no of pizzas bought:10
#  Enter the no of puffs bought:12
#  Enter the no of cool drinks bought:5


#  Sample Output 1:
#  Bill Details
#  No of pizzas:10
#  No of puffs:12
#  No of cooldrinks:5
#  Total price=1290
#  ENJOY THE SHOW!!

pizza = int(input("Enter the no of pizzas bought : "))
puffs = int(input("Enter the no of puffs bought : "))
cold_drink = int(input("Enter the no of Cool Drink bought : "))

tt = pizza* 100 + puffs *20 + cold_drink *10 

print("Nill Details ")
print("Mo of pizzas: ",pizza)
print("No of puffs: ",puffs)
print("No of cool Drink: ",cold_drink)
print("total price= ",tt)
print("ENJOY THE SHOW!!")