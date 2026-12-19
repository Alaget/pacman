import pygame, myFunc

def title_page():
    scr_size = (600, 400)
    name = "Заставка"
    screen = myFunc.set_window(scr_size, name)

    screen.fill((40,40,80))

    text_title = "Пакман"
    size_title = 55
    size_text_title = myFunc.get_size_text(text_title, size_title)
    pos_text_title = [(scr_size[0]-size_text_title[0])//2, (scr_size[1]-size_text_title[1]-30)//2]
    myFunc.blit_text(text_title, pos_text_title, (255,255,255), size_title)

    text_go = "Нажмите любую клавишу, чтобы начать"
    size_go = 15
    size_text_go = myFunc.get_size_text(text_go, size_go)
    pos_text_go = [(scr_size[0]-size_text_go[0])//2, (scr_size[1]-size_text_go[1]+90)//2]
    myFunc.blit_text(text_go, pos_text_go, (200,200,220), size_go)

    text_year = "Александр Лбов в 2026"
    size_year = 15
    size_text_year = myFunc.get_size_text(text_year, size_year)
    pos_text_year = [scr_size[0]-size_text_year[0], scr_size[1]-size_text_year[1]]
    myFunc.blit_text(text_year, pos_text_year, (200,200,220), size_year)

    pygame.display.flip()
    while myFunc.any_key(True):
        pass