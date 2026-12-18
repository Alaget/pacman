import pygame, myFunc

def records_table():
    txt = open("records/Рекорды.txt", "r", encoding="utf-8")
    lines = txt.readlines()
    txt.close()
    for i in range(len(lines)):
        lines[i] = lines[i][:-1]

    size = 50
    max_x = myFunc.get_size_text(lines[0], size)[0]
    sum_y = 0
    for line in lines:
        size_text_line = myFunc.get_size_text(line, size)
        if max_x < size_text_line[0]:
            max_x = size_text_line[0] 
        sum_y += size_text_line[1]
    max_x += myFunc.get_size_text(" -  очков", size)[0]
    scr_size = (max_x, sum_y)
    screen = pygame.display.set_mode(scr_size)
    screen.fill((20,40,80))
    
    for i in range(len(lines)):
        line_ar = lines[i].split()
        line = line_ar[0] + " - " + line_ar[1] + " очков"
        myFunc.blit_text(line, [0,i*size], (255,255,255), size)

    pygame.display.flip()
    while myFunc.any_key(True):
        pass