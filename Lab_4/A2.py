def input_symbol():
    sym = input("Введите символ: ")
    return sym
def draw_rectangle(rows, columns, sym):
    for i in range(rows):
        for j in range(columns):
            print(sym, end="")
        print()
def draw_triangle(rows, ch):
    for i in range(rows):
        for j in range(i + 1):
            print(ch, end="")
        print()
def draw_frame(rows, columns, c):
    for i in range(rows):
        for j in range(columns):
            if i == 0 or i == rows - 1:
                print(c, end="")
            elif j == 0 or j == columns - 1:
                print(c, end="")
            else:
                print(" ", end="")
        print()
n = int(input("Введите количество строк: "))
m = int(input("Введите количество столбцов: "))
sym = input_symbol()
print("\nпрямоугольник:")
draw_rectangle(n, m, sym)
print("\nправый треугольник:")
draw_triangle(n, sym)
print("\nрамка:")
draw_frame(n, m, sym)
