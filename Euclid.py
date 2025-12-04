def nod(x,y):            
    if y == 0:
        return x
    else:
        return nod(y, x % y)

def main():                       
    x = int(input('Введите 1 число: '))
    y = int(input('Введите 2 число: '))
    va = nod(x, y)
    print('nod :', va)

if __name__ == "__main__":         
    main()