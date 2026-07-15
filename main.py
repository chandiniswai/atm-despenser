"""

1) Add the activity details.

a) Mention the activity name as "ATM Cash Dispenser".

b) Introduce the program as a cash withdrawal and denomination tracker.

2) Display the welcome message.

a) Print the ATM title.

b) Explain that customers will be served one at a time.

3) Create starting variables.

a) Store available note values in the `notes` list.

b) Create `customers_served` to count total customers.

c) Create `total_dispensed` to track total cash withdrawn.

d) Create `log` to store each customer's note breakdown.

4) Use the outer while loop.

a) Use `serving = True` to keep the ATM session running.

b) Ask for the customer name and withdrawal amount.

c) Use `continue` if the amount is invalid.

5) Break the amount into notes.

a) Store the withdrawal amount in `remaining`.

b) Use an inner while loop to check each note value.

c) Use floor division `//` to calculate note count.

d) Use subtraction to reduce the remaining amount.

e) Store used notes in the `used` dictionary.

6) Update transaction records.

a) Increase the number of customers served.

b) Add the withdrawal amount to the total dispensed cash.

c) Save the customer's note breakdown in `log`.

d) Print a transaction complete message.

7) Ask for the next customer.

a) Ask whether another customer should be served.

b) Stop the outer loop if the answer is not "yes".

8) Create the daily denomination report.

a) Use an outer for loop to go through each note value.

b) Use an inner for loop to check every customer's note usage.

c) Use `.get()` to safely read note counts from each record.

d) Print only the notes that were dispensed.

9) Display the final summary.

a) Print the total number of customers served.

b) Print the total cash dispensed.

c) Print the ATM session closing message.

"""
print("ATM cash Dispenser")
print("dispencing cash for customers 1 at a time.")
print()
notes=[100,50,20,10,5]
customersserved =0
totaldispensed=0
log=[]
serving=True
while serving:
    name=input("enter customers name:")
    amount=int(input("enter the amount you want to withdraw:"))
    if amount <=0:
        print("invalid")
        continue
    print(f"dispensing {amount} for {name}")
    remaining=amount
    i=0
    used={}
    while i < len(notes):
        count=remaining//notes[i]
        if count > 0:
            print(f"{count} x {notes[i]} notes = {count * notes[i]}")
            used[notes[i]]=count
            remaining-=count*notes[i]
        i+=1
    customersserved+=1
    totaldispensed+=amount
    log.append({"name":name,"used":used})
    print(f"transaction complete!!! please collect your cash, {name}")
    again = input("next customer? (yes/no):")
    if again != "yes":
        serving=False
print("daily demomination report:")
for i in notes:
    totalnotes=0
    for entry in log:
        totalnotes+=entry["used"].get(i,0)
    if totalnotes > 0:
        print(f"{i} notes dispensed today: {totalnotes}")
print(f"customers served: {customersserved}")
print(f"total dispensed: {totaldispensed}")
print("atm session close. goodbye")