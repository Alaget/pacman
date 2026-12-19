import pygame, myFunc

def about_the_developer():
    txt = open("О разработчике.txt", "r", encoding="utf-8")
    lines = txt.readlines()
    txt.close()
    for i in range(len(lines)-1):
        lines[i] = lines[i][:-1]

    size = 30
    max_x = myFunc.get_size_text(lines[0], size)[0]
    sum_y = 0
    for line in lines:
        size_text_line = myFunc.get_size_text(line, size)
        if max_x < size_text_line[0]:
            max_x = size_text_line[0]
        sum_y += size_text_line[1]
    scr_size = (max_x, sum_y)
    name = "О разработчике"
    screen = myFunc.set_window(scr_size, name)
    screen.fill((60,0,60))

    for i in range(len(lines)):
        size_text_line = myFunc.get_size_text(lines[i], size)
        myFunc.blit_text(lines[i], [(scr_size[0]-size_text_line[0])//2,i*(size)], (255,255,255), size)

    pygame.display.flip()
    while myFunc.any_key(True):
        pass