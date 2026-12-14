#Test some results
import CollatzDebrock as cd
import pandas as pd

#Loop through all 3 values that have 1 as final loop
def test_three_loop(stop):
    res = pd.DataFrame({
        'Nr': [1],
        'z': [2],
        'z_last': [2]
    })

    test = 4
    cnt = 2

    while cnt < int(stop):
        df = cd.zCollatzList(z=test, prime=3)
        if (df['zn'].iloc[-3] != 13 and df['zn'].iloc[-1] == 1):
            z_last = df['z'].iloc[-1]
            res = pd.concat([res, pd.DataFrame({'Nr': [cnt], 'z': [test], 'z_last': [z_last]})])
            cnt = cnt + 1
        if (test + 1) % 3 == 0:
            test = test + 2
        else: test = test + 1
    print(res)

test_three_loop(20)
#print(cd.zCollatzList(z=715,prime=3))