import pygame, myFunc, MyLabyrinth, MyEntities

def game():
    fps = 50
    std_speed_tile_in_sec = 11
    std_frames_move = fps // std_speed_tile_in_sec
    clock = pygame.time.Clock()
    
    size_coeff = 2.5
    tile_size = 8 * size_coeff

    lab = MyLabyrinth.Labyrinth("level1.txt", size_coeff)
    scr_size = [lab.m*tile_size, lab.n*tile_size]
    screen = pygame.display.set_mode(scr_size)
    lab_img = lab.return_lab_img()    

    pac = MyEntities.Pacman(20, 14, std_frames_move, lab, size_coeff)

    red = MyEntities.Ghost(4, 26, std_frames_move, lab, size_coeff, "sprites/ghosts/red.png", pac)
    pink = MyEntities.Ghost(4, 1, std_frames_move, lab, size_coeff, "sprites/ghosts/pink.png", pac)
    blue = MyEntities.Ghost(31, 26, std_frames_move, lab, size_coeff, "sprites/ghosts/blue.png", pac)
    orange = MyEntities.Ghost(31, 1, std_frames_move, lab, size_coeff, "sprites/ghosts/orange.png", pac)
    ghosts = [red, pink, blue, orange]

    lives = 2
    score = 0

    pygame.display.flip()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    pac.next_vector = 1
                elif event.key == pygame.K_LEFT:
                    pac.next_vector = 2
                elif event.key == pygame.K_DOWN:
                    pac.next_vector = 3
                elif event.key == pygame.K_UP:
                    pac.next_vector = 4
                elif event.key == pygame.K_ESCAPE:
                    while myFunc.any_key(True) : pass
                                    
        delta = clock.tick(fps) / 1000.0

        screen.fill((0,0,0))

        screen.blit(lab_img, (0,0))
        lab.draw_dots()
        # lab.draw_net()

        pac.next_frame()
        pac.move() 
        pac.draw()
        # pac.draw_array_pos(tile_size)


        red.move(pac.pos_i, pac.pos_j)

        pink_targ_i = pac.pos_i
        pink_targ_j = pac.pos_j
        if pac.vector == 1:
            pink_targ_j += 4
        elif pac.vector == 2:
            pink_targ_j -= 4
        elif pac.vector == 3:
            pink_targ_i += 4
        elif pac.vector == 4:
            pink_targ_i -= 4
        pink.move(pink_targ_j, pink_targ_j)

        opor_i = pac.pos_i
        opor_j = pac.pos_j
        if pac.vector == 1:
            opor_j += 2
        elif pac.vector == 2:
            opor_j -= 2
        elif pac.vector == 3:
            opor_i += 2
        elif pac.vector == 4:
            opor_i -= 2
        t_i = red.pos_i - (red.pos_i - opor_i)*2
        t_j = red.pos_j - (red.pos_j - opor_j)*2
        blue.move(t_i, t_j)
        # pygame.draw.rect(screen, (255,255,255), ((t_j*tile_size, t_i*tile_size), (tile_size, tile_size)))

        if myFunc.distance((orange.pos_j, orange.pos_i), (pac.pos_j, pac.pos_i)) < 8:
            orange.move(31, 1)
        else:
            orange.move(pac.pos_i, pac.pos_j)

        for ghost in ghosts:
            ghost.next_frame()
            ghost.draw()
            if ghost.damage_event():
                lives -= 1
                pac.restart()
                for ghost in ghosts:
                    ghost.restart()
            # ghost.draw_array_pos(tile_size) 
        

        score += pac.dot_event()
        myFunc.blit_text("Счёт", (4, int(2*size_coeff)), (255,255,255), int(11*size_coeff))
        myFunc.blit_text(str(score), (4, int(14*size_coeff)), (255,255,255), int(9*size_coeff))

        for i in range(lives):
            life_img = myFunc.load_img("sprites/pacman/pacman3.png", size_coeff, (0,0,0))
            screen.blit(life_img, (i*13*size_coeff, scr_size[1]-13*size_coeff))

        pygame.display.flip()

        if lab.dots == 0 or lives < 0:
            running = False