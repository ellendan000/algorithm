import sys

_num = None
_randoms_list = []

for line in sys.stdin:
    try:
        input = int(line)
    except:
        print('input error')
        continue

    if _num is None:
        if input < 1 or input > 1000:
            print('input over range')
            continue
        _num = input
    else:
        if input < 1 or input > 500:
            print('input over range')
            continue
        
        _randoms_list.append(input)
        if len(_randoms_list) == _num:
            break

_result = list(set(_randoms_list))
_result.sort()
print('--result--')
for i in _result:
    print(i)
