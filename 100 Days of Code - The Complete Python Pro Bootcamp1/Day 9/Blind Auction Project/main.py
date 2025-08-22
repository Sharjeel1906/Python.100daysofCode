from art import logo
print(logo)

def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")
bids={}
continue_bid = True
while continue_bid == True :
    name = input("What is your name ?")
    price = int(input("What is price?"))
    bids[name] = price
    should_continue = input("is there is anyone else ")
    if should_continue == "no":
        continue_bid = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n"*25)



