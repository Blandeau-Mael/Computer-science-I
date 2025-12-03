import unittest

def p(n, h):
    '''p funktionen är en rekursiv funktion som kallar sigsjälv med det garnet som är kvar.
    args:
    n: meter garn som är kvar.
    h: lista h[i] är priset för en halsduk av längd i.
    returns:
    int, maximala pengarna man får.
    '''
    if n <= 0: #Basfall
        return 0 
    max_income = 0 #minimalt lägger vi 0 i inkomst
    for i in range(1, n + 1):
        if i < len(h):
            income = h[i] + p(n - i, h) #rekursivt anrop
            max_income = max(max_income, income)
    return max_income

def p_cache(n, h, memo=None):
    '''p_cache funktionen är en rekursiv funktion som kallar sig själv med det garnet som är kvar.
    den skiljer sig från förra genom att den sparar så fort den har beräknat ett p, och då dlipper beräkna det flera gånger.
    args:
    n: meter garn som är kvar.
    h: lista h[i] är priset för en halsduk av längd i.
    memo: dict. för att inte flera gånger beräkna samma maximala p värde.
    returns:
    int, maximala pengarna man får.
    '''
   
    if memo is None:
        memo = {}
    if n <= 0:
        return 0
    if n in memo:
        return memo[n]
 
    max_income = 0
    for i in range(1, n + 1):
        if i < len(h):
            income = h[i] + p_cache(n - i, h, memo)
            max_income = max(max_income, income)
    memo[n] = max_income
    return max_income


def test_p():
    #Ett fall vi vet om:
    h = [0, 2, 5, 6, 9] + [0] * 10 
    n = 5
    max_income = p(n, h)
    assert max_income == 12
    
    #gränsfall:
    #n = 0
    max_income = p(0, h)
    assert max_income == 0
    
    #gränsfall:
    #n < 0
    max_income = p(-3, h)
    assert max_income == 0
    
    #h = [] (borde inte sälja något då)
    max_income = p(n, []) 
    assert max_income == 0
    
def test_p_cache():
    #Ett fall vi vet om:
    h = [0, 2, 5, 6, 9] + [0] * 10 
    n = 5
    max_income = p_cache(n, h)
    assert max_income == 12
    
    #gränsfall:
    #n = 0
    max_income = p_cache(0, h)
    assert max_income == 0
    
    #gränsfall:
    #n < 0
    max_income = p_cache(-3, h)
    assert max_income == 0
    
    #h = [] (borde inte sälja något då)
    max_income = p_cache(n, []) 
    assert max_income == 0
    
test_p()
test_p_cache()