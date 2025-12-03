import sys

def grammar(rules):
    '''This function breaks down the input rules and stores them in dictionaries.
    
    Args:
    List of the different rules inputed
    
    Returns:
    Dictionaries of different type of rules, and also the start variable.
    
    '''
    terminal_rules = {}      
    variable_rules = {}      
    start_variable = None

    for i, rule in enumerate(rules):
        head, prod = rule.split()
        if i == 0:
            start_variable = head

        if len(prod) == 1 and prod.islower(): 
            if prod not in terminal_rules:
                terminal_rules[prod] = set()
            terminal_rules[prod].add(head)
            
        else:
            key = (prod[0], prod[1])
            if key not in variable_rules:
                variable_rules[key] = set()
            variable_rules[key].add(head)

    return start_variable, terminal_rules, variable_rules

def cyk(string, start_var, terminal_rules, variable_rules):
    '''This is a classic cyk algorithm, we use a matrix to check all the possibilities with our string, to see if the grammar rules apply.
    
    Args:
    All grammar rules
    The string we are studying
    
    Returns:
    False: if it is not possible
    True: if the string works with the grammar
    
    '''
    n = len(string)
    if n == 0:
        return False

    P = [[set() for _ in range(n)] for _ in range(n)] #Vi skapar matrisen P

    for i in range(n):
        char = string[i]
        if char in terminal_rules:
            P[i][0].update(terminal_rules[char])

    for length in range(2, n+1):
        for i in range(n - length + 1):
            for k in range(1, length):
                left = P[i][k-1]
                right = P[i+k][length-k-1]
                for B in left:
                    for C in right:
                        if (B, C) in variable_rules:
                            P[i][length-1].update(variable_rules[(B, C)])

    if start_var in P[0][n-1]:
        return True
    else:
        return False 

def main():
    input_lines = sys.stdin.read().splitlines()

    n = int(input_lines[0]) #Antal regler
    grammar_rules = input_lines[1:n+1]
    m = int(input_lines[n+1]) #antal stränger
    test_strings = input_lines[n+2:n+2+m]

    start_var, terminal_rules, variable_rules = grammar(grammar_rules)

    for s in test_strings:
        print("yes" if cyk(s, start_var, terminal_rules, variable_rules) else "no")

if __name__ == "__main__":
    main()