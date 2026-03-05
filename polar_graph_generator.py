import os
from math import cos, sin, radians
import pygame
import random

def pick_num_curves():
    num_curves = int(input("How many curves would you like? Must choose a number between 1 and 4: "))
    while (num_curves not in range(1, 5)):
        num_curves = int(input("How many curves would you like? Must choose a number between 1 and 4: "))

    return num_curves
    
def pick_colors(num_curves):
    use_custom = input("Would you like to use a custom color pallete? If not, colors will be random. Please type \'y\' or \'n\': ")
    while (use_custom not in ['y', 'n']):
        print("Invalid choice. Please try again.")
        use_custom = input("Would you like to use a custom color pallete? If not, colors will be random. Please type \'y\' or \'n\': ")
    if (use_custom == 'n'): return []
    else:
        colors = []
        for i in range(num_curves):
            valid_color = False
            while not valid_color:
                color_input = input(f"Color {i+1} - \nPlease enter in the form \'r,g,b\', where r, g, and b are all between 0 and 255 (inclusive): ")

                try:
                    parts = color_input.split(',')
                    rgb = [int(p.strip()) for p in parts]

                    if len(rgb) == 3 and all(0 <= val <= 255 for val in rgb):
                        colors.append(tuple(rgb))
                        valid_color = True
                    else:
                        print("Invalid range or count. Ensure you provide 3 numbers between 0 and 255, separated by commas.")
                except ValueError:
                    print("Invalid format. Please use numbers only (e.g., 255,128,0).")

    return colors

def create_maurer_rose(n, d, size):
    points =[]
    for i in range(1000):
        k = i * d
        r = size * sin(radians(n * k))
        x = r * cos(radians(k))
        y = r * sin(radians(k))
        points.append((width / 2 + x, height / 2 + y))
    return points

def get_new_rose_data(num_curves, selected_colors):
    ns = []
    ds = []
    colors = []
    points_list = []
    for i in range(num_curves):
        rand_denom = random.randint(3,7)
        n = (random.randint(4, 15) / rand_denom)
        d = (random.randint(30, 100) / rand_denom)
        ns.append(n)
        ds.append(d)
        if selected_colors == []:
            color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
        else:
            color = selected_colors[i]
        colors.append(color)
        size = 350
        points_list.append(create_maurer_rose(n, d, size))
    return ns, ds, colors, points_list

def draw_from_data(screen, background_color, colors, points_list, num_curves):
    screen.fill(background_color)
    for i in range(num_curves):
        pygame.draw.lines(screen, colors[i], False, points_list[i], 1)
    
def save_image(screen):
    if not os.path.exists("saved_patterns"):
        os.makedirs("saved_patterns")
    i = 0
    while os.path.exists(f"saved_patterns/pattern_{i}.png"):
        i += 1
    pygame.image.save(screen, f"saved_patterns/pattern_{i}.png")
    print(f"Image saved as pattern_{i}.png")


if __name__ == "__main__":
    pygame.init()
    pygame.font.init()
    font = pygame.font.SysFont("Arial", 24)
    show_info = False
    history = []

    background_color = (0, 0, 0)
    num_curves = pick_num_curves()
    selected_colors = pick_colors(num_curves)
    width, height = 900, 800
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Maurer Rose Graphs')
    clock = pygame.time.Clock()
    print("Press \'h\' to toggle showing n and d values.")

    # Draw initial pattern
    ns, ds, colors, points_list = get_new_rose_data(num_curves, selected_colors)
    draw_from_data(screen, background_color, colors, points_list, num_curves)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    history.append((ns, ds, colors, points_list))
                    if len(history) > 5:
                        history.pop(0)
                    ns, ds, colors, points_list = get_new_rose_data(num_curves, selected_colors)
                    draw_from_data(screen, background_color, colors, points_list, num_curves)

                if event.key == pygame.K_LEFT:
                    if len(history) > 0:
                        ns, ds, colors, points_list = history.pop()
                        draw_from_data(screen, background_color, colors, points_list, num_curves)
                    else:
                        print("No more history!")
                
                if event.key == pygame.K_s:
                    save_image(screen)
                if event.key == pygame.K_h:
                    show_info = not show_info

        if show_info:
            for i in range(num_curves):
                n_text = font.render(f"n{i} = {round(ns[i], 2)}", True, (128, 128, 128))
                d_text = font.render(f"d{i} = {round(ds[i], 2)}", True, (128, 128, 128))
                screen.blit(n_text, (20, 10 + 60*i))
                screen.blit(d_text, (20, 40 + 60*i))

        pygame.display.flip()
        clock.tick(30)  # Cap the frame rate

    pygame.quit()