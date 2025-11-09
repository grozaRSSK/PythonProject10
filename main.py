import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk, ImageSequence
import pygame
import os

pygame.mixer.init()

try:
    if os.path.exists(r"C:\Users\user\OneDrive\Desktop\Smeshariki_-_Marafonec_Phonk_remix_79399828.mp3"):
        pygame.mixer.music.load(r"C:\Users\user\OneDrive\Desktop\Smeshariki_-_Marafonec_Phonk_remix_79399828.mp3")  # явно работает
        pygame.mixer.music.play(-1)
        print("Фоновая музыка запущена!")
    else:
        print("Файл background_music.mp3 не найден")
except FileNotFoundError:
    print("Не удалось запустить музыку")

# добавление записи в историю
def add_to_history(action):
    history_listbox.insert(tk.END, action)

# выход
def exit_program():
    root.destroy()

# О программе
def about_program():
    add_to_history("О программе")
    about_window = tk.Toplevel(root)
    about_window.title("О программе")
    about_window.geometry("500x268")
    about_window.resizable(False, False)

    about_label = tk.Label(about_window, text="Программа для работы с массивом данных.\nВариант 10.\n\nРазработать двумерный массив, содержащий 5 записей,\nподходящих под критерии: порядковый номер, имя, возраст,\nпобедное место, счет.\nОтсортировать массив по возрасту, после чего посчитать\nсреднее арифметическое по баллам.", font=("Arial", 12))
    about_label.pack(pady=20)
    close_button = tk.Button(about_window, text="Закрыть", command=about_window.destroy)
    close_button.pack(pady=2)

# очистка
def clear_fields():
    add_to_history("Поля ввода очищены")
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_place.delete(0, tk.END)
    entry_score.delete(0, tk.END)

# имя только буквы
def validate_name(char):
    return char.isalpha()

#  чиселы только цифры
def validate_number(char):
    return char.isdigit()

#  добавления записи в массив
def add_record():
    name = entry_name.get().strip()
    age = entry_age.get().strip()
    place = entry_place.get().strip()
    score = entry_score.get().strip()

    if not (name and age and place and score):
        messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
        return

    # проверка имени
    if not name.isalpha():
        messagebox.showerror("Ошибка", "Имя должно содержать только буквы!")
        return
    try:
        age = int(age)
        place = int(place)
        score = int(score)
    except ValueError:
        messagebox.showerror("Ошибка", "Возраст, место и счёт должны быть числами!")
        return

    # проверка возраста
    if age < 12 or age > 65:
        messagebox.showerror("Ошибка", "Возраст должен быть от 12 до 65 лет!")
        return

    # проверка места
    if place <= 0:
        messagebox.showerror("Ошибка", "Место должно быть положительным числом!")
        return

    # проверка счета
    if score < 0:
        messagebox.showerror("Ошибка", "Счёт не может быть отрицательным!")
        return

    record = [len(data) + 1, name, age, place, score]
    data.append(record)
    add_to_history(f"Добавлена запись: {record}")

    update_table()
    clear_fields()

# обновление таблицы
def update_table():
    for row in table.get_children():
        table.delete(row)
    for record in data:
        table.insert("", tk.END, values=record)

# сортировка возраста и подсчёт среднего арифмет.
def calculate_and_sort():
    if not data:
        messagebox.showwarning("Предупреждение", "Нет данных для обработки!")
        return

    data.sort(key=lambda x: x[2]) # возраст сортировка
    update_table()
    add_to_history("Массив отсортирован по возрасту")

    total_score = sum(record[4] for record in data)  # средне арифмет.
    average_score = total_score / len(data)
    result_label.config(text=f"Средний балл: {average_score:.2f}")
    add_to_history(f"Рассчитан средний балл: {average_score:.2f}")


def animate_gif(canvas, photo_images, frame_index=0): #  анимация GIF
    if not hasattr(root, 'animation_running') or not root.animation_running:
        return

    canvas.itemconfig(bg_image_id, image=photo_images[frame_index])
    next_frame = (frame_index + 1) % len(photo_images)
    root.after(100, animate_gif, canvas, photo_images, next_frame)  # 100ms задержка между кадрами

def load_animated_gif(): # загрузка анимированного GIF
    try:
        gif_path = r"C:\Users\user\OneDrive\Desktop\то что надо.gif"

        if not os.path.exists(gif_path):
            print("Файл не найден!")
            return None, None

        gif = Image.open(gif_path)
        photo_images = []
        for frame in ImageSequence.Iterator(gif):
            if frame.mode != 'RGBA':
                frame = frame.convert('RGBA')
            frame = frame.resize((900, 600), Image.Resampling.LANCZOS)
            photo_image = ImageTk.PhotoImage(frame)
            photo_images.append(photo_image)

        return gif, photo_images

    except Exception as e:
        print(f"Не удалось загрузить анимированный GIF: {e}")
        return None, None

# основное окно
root = tk.Tk()
root.title("Практическая работа №8")
root.geometry("900x600")
root.resizable(False, False)

# флаг управления анимацией
root.animation_running = True

data = [] # хранение информации
canvas = tk.Canvas(root, width=900, height=600, highlightthickness=0)
canvas.pack(fill="both", expand=True)

gif, photo_images = load_animated_gif() # загрузка GIF

if photo_images:
    bg_image_id = canvas.create_image(0, 0, image=photo_images[0], anchor="nw")
    canvas.photo_images = photo_images
    root.after(0, animate_gif, canvas, photo_images)
else:
    bg_image_id = canvas.create_rectangle(0, 0, 900, 600, fill='white', outline='')
    print("Анимированный GIF не загружен, используется белый фон")

name_validator = root.register(validate_name)
number_validator = root.register(validate_number)

# элементы управления
frame_input = tk.Frame(canvas, bg='white', relief='solid', bd=0.7)
canvas.create_window(450, 50, window=frame_input)

tk.Label(frame_input, text="Имя:", font=("Arial", 10), bg='white').grid(row=0, column=0, padx=5)
entry_name = tk.Entry(frame_input, width=20, font=("Arial", 10), validate="key", validatecommand=(name_validator, '%S'))
entry_name.grid(row=0, column=1, padx=5)

tk.Label(frame_input, text="Возраст:", font=("Arial", 10), bg='white').grid(row=0, column=2, padx=5)
entry_age = tk.Entry(frame_input, width=10, font=("Arial", 10), validate="key", validatecommand=(number_validator, '%S'))
entry_age.grid(row=0, column=3, padx=5)

tk.Label(frame_input, text="Место:", font=("Arial", 10), bg='white').grid(row=0, column=4, padx=5)
entry_place = tk.Entry(frame_input, width=10, font=("Arial", 10), validate="key", validatecommand=(number_validator, '%S'))
entry_place.grid(row=0, column=5, padx=5)

tk.Label(frame_input, text="Счёт:", font=("Arial", 10), bg='white').grid(row=0, column=6, padx=5)
entry_score = tk.Entry(frame_input, width=10, font=("Arial", 10), validate="key", validatecommand=(number_validator, '%S'))
entry_score.grid(row=0, column=7, padx=5)

# кнопки управления
frame_buttons = tk.Frame(canvas)
canvas.create_window(450, 100, window=frame_buttons)

btn_add = tk.Button(frame_buttons, text="Добавить запись", command=add_record, font=("Arial", 10))
btn_add.grid(row=0, column=0, padx=8)

btn_sort_calc = tk.Button(frame_buttons, text="Сортировать и посчитать", command=calculate_and_sort, font=("Arial", 10))
btn_sort_calc.grid(row=0, column=1, padx=8)

btn_clear = tk.Button(frame_buttons, text="Очистить", command=clear_fields, font=("Arial", 10))
btn_clear.grid(row=0, column=2, padx=8)

btn_about = tk.Button(frame_buttons, text="О программе", command=about_program, font=("Arial", 10))
btn_about.grid(row=0, column=3, padx=8)

btn_exit = tk.Button(frame_buttons, text="Выход", command=exit_program, font=("Arial", 10))
btn_exit.grid(row=0, column=4, padx=8)

# таблица данных
frame_table = tk.Frame(canvas, bg='white', relief='solid', bd=0.7)
canvas.create_window(450, 300, window=frame_table)

columns = ("№", "Имя", "Возраст", "Место", "Счёт")
table = ttk.Treeview(frame_table, columns=columns, show="headings", height=9)
for col in columns:
    table.heading(col, text=col)
    table.column(col, width=175)

# добавление скроллбар для таблицы
scrollbar_table = ttk.Scrollbar(frame_table, orient=tk.VERTICAL, command=table.yview)
table.configure(yscrollcommand=scrollbar_table.set)
table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar_table.pack(side=tk.RIGHT, fill=tk.Y)

# вывода результата
result_label = tk.Label(canvas, text="Средний балл: ", font=("Arial", 12, "bold"), bg='white', relief='solid', bd=1)
canvas.create_window(100, 500, window=result_label)

# история действий
frame_history = tk.Frame(canvas, bg='white', relief='solid', bd=1, width=500, height=150)  # ЯВНО задал ширину и высоту
frame_history.pack_propagate(False)  # Запрещаем автоматическое изменение размера

canvas.create_window(600, 500, window=frame_history)

history_label = tk.Label(frame_history, text="История действий:", font=("Arial", 12, "bold"), bg='white')
history_label.pack(anchor=tk.W)

history_listbox = tk.Listbox(frame_history, height=8, font=("Arial", 10))
history_listbox.pack(fill=tk.BOTH, expand=True, pady=5)

# добавление скроллбар для истории
scrollbar_history = ttk.Scrollbar(history_listbox, orient=tk.VERTICAL, command=history_listbox.yview)
history_listbox.configure(yscrollcommand=scrollbar_history.set)
scrollbar_history.pack(side=tk.RIGHT, fill=tk.Y)

# Запуск
root.mainloop()
input("Нажмите Enter для завершения...")
pygame.mixer.music.stop()