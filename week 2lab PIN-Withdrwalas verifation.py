
balance = 500
pin = "1977"  #set your pin

# PIN Verfiction
entered_pin = input("Enter you pin:")
if entered_pin != pin:
  print("Incorrect pin. Translation canceled.")
else:
 
    Withdraw_amount = int(input("Enter withdrwal amount:"))
    if Withdraw_amount <=0:
      print("Please enter a positive amount.")
    elif Withdraw_amount > balance:
      print("insuficient funds!")
    else:
      balance -=Withdraw_amount
      print("Withdrawal successful! Remaining balance:{balance}")
       