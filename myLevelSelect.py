import pygame, MyButtons, pathlib, myFunc

def level_select():
    scr_size = (600, 400)
    name = "Выбор уровня"
    screen = myFunc.set_window(scr_size, name)

    buttons = MyButtons.Buttons()

    buttons_names = []
    level = 0
    folder = pathlib.Path("levels")
    for path in folder.glob(f"level*.txt"):
        level += 1
        buttons_names.append(f"{level} уровень")
    
    pos_list = (60, 60)
    button_vert_size = 50
    size_list = (scr_size[0]//3, (button_vert_size+15)*len(buttons_names))
    buttons.add_vert_list_buttons(pos_list, size_list, 15, (20,20,70),
                                  buttons_names, (255,255,255))
    
    mouse_down = False
    mx = 0
    my = 0
    running = True
    while running:
        screen.fill((30,30,50))
        buttons.show_buttons()
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return 1
            elif event.type == pygame.MOUSEMOTION:
                (mx, my) = event.pos
                buttons.set_focus(mx, my)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_down = True
            elif event.type == pygame.MOUSEBUTTONUP:
                if mouse_down:
                    button_text = buttons.get_down_button(mx, my)
                    if button_text != None:
                        return int(button_text[0])
                mouse_down = False