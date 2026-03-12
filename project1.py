#!/usr/bin/env python3

#File:         project1.py
#Author:       Jose Gonzalez
#Date:        2/27/2026
#Section:     30001
#Email:       joseg7211@student.vvc.edu
#Description: This program prompts for inputs of variable titles and propositional operations
#               it then prints out a chart of the propositional operations givens results, and if input incorrect it prompts again

#checks to see if input in numerical
def has_numbers(inputString):
    return any(char.isdigit() for char in inputString)

#implication operator
def implies(p, q):
    return not p or q

#loops until chart can be properly made
while True:
    #prompts for first input label
    while True:
        try:
            var1 = str(input("Enter first var as a single letter: "))
            char1 = [*var1]
            if len(char1) == 1 and not has_numbers(var1):
                break
            else:
                print("Invalid input, must be a single letter.")
        except ValueError:
            print("Invalid input, must be a single letter.")

    #prompts for second input lable
    while True:
        try:
            var2 = str( input("Enter second var letter: "))
            char2 = [*var2]
            if len(char2) == 1 and not has_numbers(var2) and var2 != var1:
                break
            else:
                print("Invalid input, must be a single letter different than first.")
        except ValueError:
            print("Invalid input, must be a single litter different than first.")


    #a list of all characters that can be in inputed operation
    validops = [var1,var2, "^", "v", "-", ">", "<", "~", "*"]

    print("\nAvailable operators, AND: ^, OR: v, CONDITIONAL:->, BICONDITIONAL:<->, NOT:~, XOR:*. Max of 2 operation per chart")

    #checks operator input and makes sure its allowable (doesn't check for position of operators)
    while True:
        try:
            firstop = input("first operation (ex of proper format: q^p, ~q, p<->q): ")      
            if all(char in validops for char in firstop):
                break
            else:
                print("doesn't contain valid operator")
        except ValueError:
            print("doesn't contain valid input")

    while True:
        try:
            secop = input("second operation: ")
            if all(char in validops for char in secop):
                break
            else:
                print("doesn't contain valid operator")
        except ValueError:
            print("doesn't contain valid operator")

    #normalizes input
    firstop = "".join(firstop.split())
    secop = "".join(secop.split())

    #lists of final values that are printed
    op1Val = []
    op2Val = []
    v1v = [True, True, False, False]
    v2v = [True, False, True, False]

    #AND
    if("^" in firstop):
        if(firstop.index(var1) == 0 and firstop.index(var2) == 2):
           op1Val = [v1v[0] and v2v[0], v1v[1] and v2v[1], v1v[2]and v2v[2], v1v[3] and v2v[3]]
        else:
            op1Val = [v2v[0] and v1v[0], v2v[1] and v1v[1], v2v[2]and v1v[2], v2v[3] and v1v[3]]

    if("^" in secop):
        if(secop.index(var1) == 0 and secop.index(var2) == 2):
           op2Val = [v1v[0] and v2v[0], v1v[1] and v2v[1], v1v[2]and v2v[2], v1v[3] and v2v[3]]
        else:
            op2Val = [v2v[0] and v1v[0], v2v[1] and v1v[1], v2v[2]and v1v[2], v2v[3] and v1v[3]]    
    #NOT
    if("~" in firstop):
        if(var1 in firstop):
           op1Val = [not v1v[0], not v1v[1], not v1v[2], not v1v[3]]
        else:
            op1Val = [not v2v[0], not v2v[1], not v2v[2], not v2v[3]]

    if("~" in secop):
        if(var1 in secop):
           op2Val = [not v1v[0], not v1v[1], not v1v[2], not v1v[3]]
        else:
            op2Val = [not v2v[0], not v2v[1], not v2v[2], not v2v[3]]
    #OR
    if("v" in firstop):
        if(firstop.index(var1) == 0 and firstop.index(var2) == 2):
           op1Val = [v1v[0] or v2v[0], v1v[1] or v2v[1], v1v[2] or v2v[2], v1v[3] or v2v[3]]
        else:
            op1Val = [v2v[0] or v1v[0], v2v[1] or v1v[1], v2v[2]or v1v[2], v2v[3] or v1v[3]]

    if("v" in secop):
        if(secop.index(var1) == 0 and secop.index(var2) == 2):
           op2Val = [v1v[0] or v2v[0], v1v[1] or v2v[1], v1v[2] or v2v[2], v1v[3] or v2v[3]]
        else:
            op2Val = [v2v[0] or v1v[0], v2v[1] or v1v[1], v2v[2] or v1v[2], v2v[3] or v1v[3]]  
    #IF-THEN
    if("->" in firstop and firstop.index("->")==1):
        if(firstop.index(var1) == 0 and firstop.index(var2) == 3):
           op1Val = [implies(v1v[0],v2v[0]),implies(v1v[1],v2v[1]),implies(v1v[2],v2v[2]), implies(v1v[3],v2v[3])]
        else:
            op1Val = [implies(v2v[0],v1v[0]),implies(v2v[1],v1v[1]),implies(v2v[2],v1v[2]), implies(v2v[3],v1v[3])]


    if("->" in secop and secop.index("->")==1):
        if(secop.index(var1) == 0 and secop.index(var2) == 3):
           op2Val = [implies(v1v[0],v2v[0]),implies(v1v[1],v2v[1]),implies(v1v[2],v2v[2]), implies(v1v[3],v2v[3])]
        else:
            op2Val = [implies(v2v[0],v1v[0]),implies(v2v[1],v1v[1]),implies(v2v[2],v1v[2]), implies(v2v[3],v1v[3])]

    #IF-AND-ONLY-IF
    if("<->" in firstop and firstop.index("<->")==1):
        if(firstop.index(var1) == 0 and firstop.index(var2) == 4):
           op1Val = [v1v[0] == v2v[0], v1v[1] == v2v[1], v1v[2] == v2v[2], v1v[3] == v2v[3]]
        else:
            op1Val = [v2v[0] == v1v[0], v2v[1] == v1v[1], v2v[2] == v1v[2], v2v[3] == v1v[3]]

    if("<->" in secop and secop.index("<->")==1):
        if(secop.index(var1) == 0 and secop.index(var2) == 4):
           op2Val = [v1v[0] == v2v[0], v1v[1] == v2v[1], v1v[2] == v2v[2], v1v[3] == v2v[3]]
        else:
            op2Val = [v2v[0] == v1v[0], v2v[1] == v1v[1], v2v[2] == v1v[2], v2v[3] == v1v[3]] 

    #XOR
    if("*" in firstop):
        if(firstop.index(var1) == 0 and firstop.index(var2) == 2):
           op1Val = [v1v[0] ^ v2v[0], v1v[1] ^ v2v[1], v1v[2] ^ v2v[2], v1v[3] ^ v2v[3]]
        else:
            op1Val = [v2v[0] ^ v1v[0], v2v[1] ^ v1v[1], v2v[2]^ v1v[2], v2v[3] ^ v1v[3]]

    if("*" in secop):
        if(secop.index(var1) == 0 and secop.index(var2) == 2):
           op2Val = [v1v[0] ^ v2v[0], v1v[1] ^ v2v[1], v1v[2] ^ v2v[2], v1v[3] ^ v2v[3]]
        else:
            op2Val = [v2v[0] ^ v1v[0], v2v[1] ^ v1v[1], v2v[2] ^ v1v[2], v2v[3] ^ v1v[3]]  

    if len(op1Val) != 4 or len(op2Val) != 4:
        print ("INPUTED OPERATIONS INCORRECT PLEASE TRY AGAIN\n")
        continue
    print(" ",var1," | ", var2, " | ", firstop, " | ", secop)
    for i in range(4):
        print(v1v[i], "|",v2v[i],"|",op1Val[i],"|",op2Val[i])
    break

input("Press ENTER to exit")
                                                           
