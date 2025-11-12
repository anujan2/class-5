buy=int(input("Enter the buying price:"))
sell=int(input("Enter the selling price:"))
if buy==sell:
    print("No profit no loss")
elif buy<sell:
    print("profit is", sell-buy)
else:
     print("Loss is", buy-sell)

