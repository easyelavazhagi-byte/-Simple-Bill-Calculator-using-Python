print("------ Simple Bill Calculator ------") 
price = float(input("Enter item price: ")) 
quantity = int(input("Enter quantity: ")) 
total = price * quantity 
gst = total * 0.18 
final_bill = total + gst 
print() 
print("Total  Amount = Rs.",  round(total, 2)) 
print("GST  (18%) = Rs.",  round (gst, 2)) 
print("Final  Bill Amount  =  Rs.",  round (final_bill, 2))
