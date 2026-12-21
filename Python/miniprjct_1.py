days=int(input())
cost=int(input())
spcl=int(input())
food_cost=days*cost
spcl_cost=spcl*cost+spcl*60
grandtotal=spcl_cost+food_cost
total=grandtotal-(grandtotal*0.05)
print(f"Food cost{food_cost:.2f} special cost {spcl_cost:.2f} total {total:.2f} grandtotl:{grandtotal}")