def save_ppm(filename, width, height, pixels):
    """Сохраняет изображение в формате PPM"""
    with open(filename, 'w') as f:
        f.write(f"P3\n{width} {height}\n255\n")
        for y in range(height):
            for x in range(width):
                r, g, b = pixels[y][x]
                f.write(f"{r} {g} {b} ")
            f.write("\n")

def make_complexity_plot():
    """График сложности алгоритмов"""
    W, H = 800, 600
    pixels = [[(255, 255, 255) for _ in range(W)] for _ in range(H)]
    
    # Рисуем оси
    for x in range(50, W - 50):
        pixels[H - 50][x] = (0, 0, 0)  # Черная ось X
    for y in range(50, H - 50):
        pixels[y][50] = (0, 0, 0)      # Черная ось Y
    
    # Красный график O(n^2) - BubbleSort
    for x in range(100, 700):
        n = (x - 50) / 6.5
        y_val = n * n / 10000.0 * 500.0
        y = H - 50 - int(y_val)
        if 50 <= y < H - 50:
            pixels[y][x] = (255, 0, 0)
    
    # Синий график O(n log n) - QuickSort
    import math
    for x in range(100, 700):
        n = (x - 50) / 6.5
        if n > 0:
            y_val = n * math.log2(n) * 500.0 / 664.0
            y = H - 50 - int(y_val)
            if 50 <= y < H - 50:
                pixels[y][x] = (0, 0, 255)
    
    save_ppm("images/complexity_plot.ppm", W, H, pixels)
    print("Первый график создан: images/complexity_plot.ppm")

def make_sorting_example():
    """Пример сортировки массива"""
    W, H = 900, 400
    pixels = [[(255, 255, 255) for _ in range(W)] for _ in range(H)]
    
    data = [5, 2, 8, 1, 9, 3, 7, 4, 6, 0]
    sorted_data = sorted(data)
    
    # Исходный массив (серые столбцы)
    for i in range(10):
        height = data[i] * 35 + 10
        x_start = 100 + i * 25
        for y in range(H - 50 - height, H - 50):
            for dx in range(20):
                if x_start + dx < W:
                    pixels[y][x_start + dx] = (128, 128, 128)
    
    # QuickSort (синие столбцы)
    for i in range(10):
        height = sorted_data[i] * 35 + 10
        x_start = 400 + i * 25
        for y in range(H - 50 - height, H - 50):
            for dx in range(20):
                if x_start + dx < W:
                    pixels[y][x_start + dx] = (0, 0, 255)
    
    # BubbleSort (красные столбцы)
    for i in range(10):
        height = sorted_data[i] * 35 + 10
        x_start = 700 + i * 25
        for y in range(H - 50 - height, H - 50):
            for dx in range(20):
                if x_start + dx < W:
                    pixels[y][x_start + dx] = (255, 0, 0)
    
    save_ppm("images/sorting_example.ppm", W, H, pixels)
    print("Второй график создан: images/sorting_example.ppm")

def convert_to_png():
    """Конвертирует PPM в PNG"""
    try:
        from PIL import Image
        Image.open("images/complexity_plot.ppm").save("images/complexity_plot.png")
        Image.open("images/sorting_example.ppm").save("images/sorting_example.png")
        print("Конвертация в PNG выполнена!")
        return True
    except:
        print("PIL не установлен, пробуем другой способ...")
        return False

# Запускаем создание
print("Создаю изображения...")
make_complexity_plot()
make_sorting_example()

# Конвертируем в PNG
convert_to_png()

print("\nГотово! Файлы созданы:")
print("  - images/complexity_plot.ppm")
print("  - images/sorting_example.ppm")
