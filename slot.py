import random
MAX_LINES =3
MAX_BET=100
MIN_BET=10
ROWS=3
COLS=3
symbols_count ={
   "A":4,
   "B":3,
   "C":5,
   "D":2
  }
def check_my_winnings(lines,symbol_values,columns):
    winings=0
    wining_lines=0
    for line in lines:
        symbol =columns[0][line]
        for column in columns:
            symbol_to_check= column[line]
            if symbol==symbol_to_check:
                return symbol_values[symbol_to_check]*line,
def get_slot_spin(symbols,rows,cols):
    all_symbols =[]
    for symbol,symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)
    columns=[]
    for _ in range(cols):
        column=[]
        current_symbols=all_symbols[:]
        for _ in range(rows):
            value=random.choice(current_symbols)
            column.append(value)
            current_symbols.remove(value)
        columns.append(column)
    return columns
def print_slot_spin(columns):
    for row in range(len(columns[0])):
        for i,column in enumerate(columns):
            if i!=len(columns)-1:
                print(column[row],end=' | ')
            else:
                print(column[row],end="\n")

        




def deposit():
    while True:
        amount = input("Enter the amount to deposit : ")
        if amount.isdigit():
            amount=int(amount)
            if amount>0:
                break
            else:
                print("Enter a valid number")
        else:
            print("Please enter  a number")
    return amount         
        
def get_lines():
    while True:
        lines=input(f"Enter number of lines between(1- {str(MAX_LINES)})?  ")
        if lines.isdigit():
            lines=int(lines)
            if lines<=MAX_LINES:
                break
            else:
                print("Enter a valid number!")
        else:
            print("Enter a number! ")
    return lines

def get_bet():
    while True:
        bet=input("Enter amount to bet on each line ($" + str(MAX_BET)+"-$"+str(MIN_BET)+") ? ")
        if bet.isdigit():
            bet=int(bet)
            if MIN_BET<=bet<=MAX_BET:
                break
            else:
                print("Enter a valid number!")
        else:
            print("Please enter a number!")
    return bet



def main():
    balance=deposit()
    lines =get_lines()
    while True:
        bet=get_bet()
        total_bet=bet*lines
        if total_bet<=balance:
            break
        else:
            print("Your balance is low, you can decrease your bet ")
    print(f"you are betting {bet} on {lines}.Total bet is equal to : {total_bet}")
    slots =get_slot_spin(symbols_count,ROWS,COLS)
    print_slot_spin(slots)
    # print(slots)
main()