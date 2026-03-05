import os
from math import cos, sin, radians
import pygame
import random

def pick_color():
    color_scheme = int(input("Choose a Color Scheme!\n1: Gold on Light Blue\n2: Red on Black\n3: Blue on Black\n4: White on Black\n\nType your response and press enter: "))
    while (color_scheme not in range(1, 5)):
        color_scheme = int(input("Choose a Color Scheme!\n1: Gold on Light Blue\n2: Red on Black\n3: Blue on Black\n4: White on Black\n\nType your response and press enter: "))
    if color_scheme == 1:
        background_color = (0, 135, 200)
        line_color = (255, 200, 0)
    elif color_scheme == 2:
        background_color = (0, 0, 0)
        line_color = (255, 0, 0)
    elif color_scheme == 3:
        background_color = (0, 0, 0)
        line_color = (0, 0, 255)
    elif color_scheme == 4:
        background_color = (0, 0, 0)
        line_color = (255, 255, 255)

    return background_color, line_color
    
def create_maurer_rose(n, d, size):
    points =[]
    for i in range(1000):
        k = i * d
        r = size * sin(radians(n * k))
        x = r * cos(radians(k))
        y = r * sin(radians(k))
        points.append((width / 2 + x, height / 2 + y))
    return points

def get_new_rose_data():
    rand_denom = random.randint(3,7)
    n = (random.randint(4, 15) / rand_denom)
    d = (random.randint(30, 100) / rand_denom)
    size = 350
    points = create_maurer_rose(n, d, size)
    return points, n, d

def draw_from_data(screen, background_color, line_color, points):
    screen.fill(background_color)
    pygame.draw.lines(screen, line_color, False, points, 1)
    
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
    show_info = True
    history = []

    background_color, line_color = pick_color()
    width, height = 900, 800
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Maurer Rose Graphs')
    clock = pygame.time.Clock()

    # Draw initial pattern
    curr_points, curr_n, curr_d = get_new_rose_data()
    draw_from_data(screen, background_color, line_color, curr_points)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    history.append((curr_points, curr_n, curr_d))
                    if len(history) > 5:
                        history.pop(0)
                    curr_points, curr_n, curr_d = get_new_rose_data()
                    draw_from_data(screen, background_color, line_color, curr_points)

                if event.key == pygame.K_LEFT:
                    if len(history) > 0:
                        curr_points, curr_n, curr_d = history.pop()
                        draw_from_data(screen, background_color, line_color, curr_points)
                    else:
                        print("No more history!")
                
                if event.key == pygame.K_s:
                    save_image(screen)
                if event.key == pygame.K_h:
                    show_info = not show_info

        if show_info:
            n_text = font.render(f"n = {round(curr_n, 2)}", True, (128, 128, 128))
            d_text = font.render(f"n = {round(curr_d, 2)}", True, (128, 128, 128))
            screen.blit(n_text, (20, 20))
            screen.blit(d_text, (20, 50))

        pygame.display.flip()
        clock.tick(30)  # Cap the frame rate

    pygame.quit()