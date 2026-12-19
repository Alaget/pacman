import pygame, myFunc, MyButtons, pathlib

def save_results(score, num_level):
    scr_size = (600, 400)
    name = f"Сохранение результата - {num_level} уровень"
    screen = myFunc.set_window(scr_size, name)

    score_text = f"Набрано очков: {score}"
    size_score_text = 50
    pos_score_text = ((scr_size[0]-myFunc.get_size_text(score_text, size_score_text)[0])//2,10)

    name = "---"
    size_name = 80
    vert_size_name = myFunc.get_size_text(name, size_name)[1]

    buttons = MyButtons.Buttons()
    size_save_button = (150, 70)
    pos_save_button = ((scr_size[0]-size_save_button[0])//2, (scr_size[1]-size_save_button[1])//2+vert_size_name+30)
    buttons.add_button(pos_save_button, size_save_button, (20, 20, 70), "Сохранить", (255, 255, 255))

    mouse_down = False
    mx = 0
    my = 0
    running = True
    while running:
        screen.fill((30, 30, 50))

        buttons.show_buttons()

        pos_name = ((scr_size[0]-myFunc.get_size_text(name, size_name)[0])//2, (scr_size[1]-vert_size_name)//2)
        myFunc.blit_text(name, pos_name, (255,255,255), size_name)

        myFunc.blit_text(score_text, pos_score_text, (255, 255, 255), size_score_text)

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif 13 <= event.key <= 122 and event.key != 32:
                    if name == "---":
                        name = ""
                    name += chr(event.key)
            elif event.type == pygame.MOUSEMOTION:
                (mx, my) = event.pos
                buttons.set_focus(mx, my)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_down = True
            elif event.type == pygame.MOUSEBUTTONUP:
                if mouse_down:
                    button_text = buttons.get_down_button(mx, my)
                    if button_text == "Сохранить":
                        path_record = f"records/records{num_level}.txt"
                        if not pathlib.Path(path_record).is_file():
                            records_file = open(path_record, "w")
                            records_file.close()
                        records_file = open(path_record, "r")
                        lines = records_file.readlines()
                        records_file.close()
                        paste = True
                        for i in range(len(lines)-1, -1, -1):
                            line_ar = lines[i].split()
                            if line_ar[0] == name:
                                if int(line_ar[1]) <= score:
                                    lines.pop(i)
                                else:
                                    paste = False 
                        records_file = open(path_record, "w")
                        if paste:
                            lines.append(f"{name} {score}\n")
                            lines = sorted(lines, key=lambda rec: int(rec.split()[1]), reverse=True)
                        for line in lines: records_file.write(line)
                        records_file.close()
                        running = False
                mouse_down = False