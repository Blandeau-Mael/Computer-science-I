def p(n, h, memo=None, path_memo=None):
    ''' Denna funktionen är en rekursiv funktion som beräknar hur många halsdukar vi kan göra för bäst pris med en längd garn.
    
    Args:
        Den använder memo som dictionary för att spara delresultaten.
        Path memo som lista för att spara vägen som togs för de resultaten.
        h är prislistan för olika längder på halsdukar.
        n är längden garn vi har kvar.
        
    Returns:
        Max_income är max antal pengar vi kan få med det garnet vi har kvar.
        best_path är första pathen för att nå max income.
    '''
    if memo is None:
        memo = {}
    if path_memo is None:
        path_memo = {}
        
    if n <= 0:
        return 0, []

    if n in memo:
        return memo[n], path_memo[n]

    max_income = 0
    best_path = []

    for i in range(1, n + 1):
        if i < len(h):
            income, path = p(n - i, h, memo, path_memo)
            income += h[i]
            if income > max_income:
                max_income = income
                best_path = [i] + path

    memo[n] = max_income
    path_memo[n] = best_path
    return max_income, best_path


def test_p():
    #Ett fall vi vet om:
    h = [0, 2, 5, 6, 9] + [0] * 10 
    n = 5
    max_income, best_path = p(n, h)
    assert max_income == 12
    assert best_path == [1, 2, 2]
    
    #gränsfall:
    #n = 0
    max_income, best_path = p(0, h)
    assert max_income == 0
    assert best_path == []
    
    #gränsfall:
    #n < 0
    max_income, best_path = p(-3, h)
    assert max_income == 0
    assert best_path == []
    
    #h = [] (borde inte sälja något då)
    max_income, best_path = p(n, []) 
    assert max_income == 0
    assert best_path == []

test_p()