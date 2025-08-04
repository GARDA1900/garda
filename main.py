def summ(a,b): 1 usage
    return a + b


def sub(a,b): 1usage
    return a - b


def mul(a,b): 1usage
    return a * b


def div(a,b): 1usage
    if b== 0:
        return "Делить на нуль нельзя"
    return a / b


def pow(a,b): 1usage new*
    return a ** b


def main(): 1usage
    while input("Для продолжения нажмите enter, для выхода q") !='q':
        a = int(input("Введите первое число -> "))
        b = int(input("Введите второе число -> "))
        c = int("Введите знак операции -> ")

        if c =="+":
            print(summ(a,b))
        elif c == "-"
            print(sub(a,b))
        elif c == "*"
            print(mul(a,b))
        elif c == "/":
            print(div(a,b))
        elif c == "^"
            print(pow(a,b))
        else:
            print("Что-то не так, попробуй еще раз")


if__name__== "__main__":
    main()

