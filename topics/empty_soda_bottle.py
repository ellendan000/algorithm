import sys

def exchange(empty_bottles, drinked_num):
    if empty_bottles == 1:
        return drinked_num
    elif empty_bottles == 2:
        return drinked_num + 1
    
    current_exchange_num = int(empty_bottles/3)
    drinked_num += current_exchange_num
    current_empty_num = current_exchange_num + empty_bottles % 3
    return exchange(current_empty_num, drinked_num)

for line in sys.stdin:
    try:
        input = int(line)
        if input > 100 or input < 1:
            print('input over range')
            continue
    except:
        print('input error')
        continue

    if input != 0:
        print(exchange(input, 0))
    else:
        break