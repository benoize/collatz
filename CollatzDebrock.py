import collections
from copyreg import dispatch_table
import math
import os
from sys import displayhook
import pandas as pd


def countDigits(num):
    s = str(num)
    res = 0
    for char in s:
        res += int(char)
    return res

def qNum(num):
    res = countDigits(num)
    while res > 9:
        print(res)
        res= countDigits(res)
    return res


def v_prime(num,prime):
    cnt = 0
    test = num
    while test % prime == 0:
        cnt += 1
        test = test // prime
    return cnt

def f_prime(num,prime):
    test = num
    while test % prime == 0:
        test = test // prime
    return test

def zNext(num, prime):
    lNum = num * (prime + 1)
    rNum = prime - (f_prime(num, prime) % prime)
    eNum = pow(prime,v_prime(num, prime))
    res = (lNum + rNum * eNum ) // prime
    return int(res)

def znNext(num, prime):
    return int(f_prime(num, prime))

def zCollatz(**kwargs):
    #Get kwargs 
    zn = kwargs['zn']
    prime = kwargs['prime'] if 'prime' in kwargs else 2

    #Define variables
    nrOfFactor = v_prime(zn, prime)
    znNoPrimeFactor = f_prime(zn, prime)
    
    #Create the extended (main) result and the result without prime factors abd put them in a dictionary
    znNextExtend = (zn * (prime + 1) + (prime - znNoPrimeFactor % prime)*pow(prime, nrOfFactor)) // prime
    znNextShort = znNextExtend //pow(prime, v_prime(znNextExtend, prime))
    znOutput = {'znCollatzExtend': znNextExtend,
                'znCollatzShort' : znNextShort}

    return znOutput

def dec_to_prime(zn,prime):
    primeRepresentation = str()
    test = zn

    #Find the largest exponent of the prime such that prime ** exponent < zn
    primeExponent = math.floor(math.log(zn)/math.log(prime))
    while primeExponent > -1:
        multipleOfPowerPrime = math.floor(test // pow(prime, primeExponent))
        primeRepresentation = f'{primeRepresentation} {multipleOfPowerPrime}'
        test = test - multipleOfPowerPrime * pow(prime, primeExponent)
        primeExponent -= 1

    # Return the prime represtentation of the decimal number
    return primeRepresentation

def write_df_to_file(pathFile,df):
    res  = isinstance(df, pd.DataFrame)
    if res:
        df.to_csv(pathFile, index = False)
    return res

def zCollatzList(**kwargs):  
    #Get kwargs 
    prime = kwargs['prime'] if ('prime' in kwargs) else 2
    z = kwargs['z']
    zn = znNext(z, prime)
    nr = 1

    # Set up the pandas dataframe
    columns = ['nr', 'zn', 'z', 'qz', 'p_rep', 'prime']
    collatzDataframe = pd.DataFrame(columns=columns)

    #Fill the first row
    primeRepresentation = dec_to_prime(zn, prime)
    newRow = pd.DataFrame({'nr'     :[nr], 
                           'zn'     :[zn], 
                           'z'      :[z], 
                           'qz'     :[qNum(zn)],
                           'p_rep'  :[primeRepresentation],
                           'prime'  :[prime]})
    collatzDataframe = pd.concat([collatzDataframe, newRow], ignore_index=True)

    #set the checker
    blnContinue = True
    while blnContinue and nr < 1000:
        nr += 1

        z = zNext(z, prime)
        zn = znNext(z, prime)
        #if znCollatzShort already appears in the list the break the loop
        if zn in list(collatzDataframe['zn']):
            blnContinue  =False
        else:
            primeRepresentation = dec_to_prime(zn, prime)
            newRow = pd.DataFrame({'nr'     :[nr], 
                                   'zn'     :[zn], 
                                   'z'      :[z],
                                   'qz'     :[qNum(zn)],
                                   'p_rep'  :[primeRepresentation],
                                   'prime'  :[prime]})
            collatzDataframe = pd.concat([collatzDataframe, newRow], ignore_index=True)
 
    #Return the dataFrame
    return collatzDataframe




def loopNumsCollatz(**kwargs):
    lowerBound = kwargs['lowerBound']
    upperBound = kwargs['upperBound']
    testNumber  = kwargs['testNumber']
    out = pd.DataFrame()
    for n in range(lowerBound,upperBound):
        prime = n
        resultDataFrame = zCollatzList(zn = testNumber, prime = prime)
        out = pd.concat([out,resultDataFrame],ignore_index=True)

    filePath = f'C:\\Temp\\collatz_{testNumber}_{lowerBound}_{upperBound}.csv'
    write_df_to_file(filePath, out)


#loopNumsCollatz(lowerBound = 2, upperBound = 5,  testNumber = 265)

df = zCollatzList(z=143, prime=2)
print(df.to_string(index=False))
