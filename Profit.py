actualprice = int(input("Please Enter The Actual price of the Product"))
sellingprice = int(input("Enter The Selling price of the product"))
if actualprice > sellingprice:
    Loss = actualprice - sellingprice
    print("It Is A Loss by " , Loss)
else:
    Profit = sellingprice - actualprice
    print("It is a Profit by ", Profit)