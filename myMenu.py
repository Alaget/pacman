import pygame, MyButtons, myLevelSelect, myFunc


def menu():
    scr_size = (600, 400)
    name = "Меню"
    screen = myFunc.set_window(scr_size, name)

    buttons = MyButtons.Buttons()
    pos_list = (60, 60)
    size_list = (scr_size[0]//3, scr_size[1]-pos_list[1]*2)
    buttons.add_vert_list_buttons(pos_list, size_list, 15, (20,20,70),
                                  ["Игра", "Помощь", "Рекорды", "О разработчике", "Выход"], (255,255,255))
    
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
            elif event.type == pygame.MOUSEMOTION:
                (mx, my) = event.pos
                buttons.set_focus(mx, my)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_down = True
            elif event.type == pygame.MOUSEBUTTONUP:
                if mouse_down:
                    button_text = buttons.get_down_button(mx, my)
                    if button_text == "Игра":
                        import myGame
                        myGame.game(myLevelSelect.level_select())
                        myFunc.set_window(scr_size, name)
                    elif button_text == "Помощь":
                        import myHelp
                        myHelp.help()
                        myFunc.set_window(scr_size, name)
                    elif button_text == "Рекорды":
                        import myRecordsTable
                        myRecordsTable.records_table(myLevelSelect.level_select())
                        myFunc.set_window(scr_size, name)
                    elif button_text == "О разработчике":
                        import myDeveloper
                        myDeveloper.about_the_developer()
                        myFunc.set_window(scr_size, name)
                    elif button_text == "Выход":
                        running = False
                mouse_down = False