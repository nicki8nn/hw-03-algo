import turtle

def draw_koch_segment(t, length, level):
    if level == 0:
        # Базовий випадок: малюємо просто пряму
        t.forward(length)
    else:
        # Складний випадок: ділимо лінію
        length /= 3.0
        
        # Малюємо першу частину
        draw_koch_segment(t, length, level - 1)
        
        t.left(60)
        draw_koch_segment(t, length, level - 1)
        
        t.right(120)
        draw_koch_segment(t, length, level - 1)
        
        # малюємо останню частину
        t.left(60)
        draw_koch_segment(t, length, level - 1)

def main():
    # Запитуємо рівень рекурсії у користувача
    try:
        level = int(input("Введіть рівень рекурсії (рекомендовано 0-4): "))
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    screen = turtle.Screen()
    screen.bgcolor("white")
    
    t = turtle.Turtle()
    t.speed(0)  # Найшвидша анімація
    t.penup()
    t.goto(-150, 90) # Початкова позиція, щоб сніжинка була по центру
    t.pendown()
    t.color("blue")

    # Сніжинка складається з трьох кривих Коха, з'єднаних у трикутник
    for _ in range(3):
        draw_koch_segment(t, 300, level)
        t.right(120)

    print("Малювання завершено! Натисніть на вікно, щоб закрити.")
    screen.exitonclick()

if __name__ == "__main__":
    main()