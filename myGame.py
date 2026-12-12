import pygame, myFunc, MyLabyrinth, MyEntities

def game():
    fps = 60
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
    red_ghost = MyEntities.Ghost(20, 16, std_frames_move, lab, size_coeff, "sprites/ghosts/red.png", pac)
    blue_ghost = MyEntities.Ghost(20, 17, std_frames_move, lab, size_coeff, "sprites/ghosts/blue.png", pac)
    orange_ghost = MyEntities.Ghost(20, 15, std_frames_move, lab, size_coeff, "sprites/ghosts/orange.png", pac)
    pink_ghost = MyEntities.Ghost(20, 13, std_frames_move, lab, size_coeff, "sprites/ghosts/pink.png", pac)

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
                else:
                    # pac.vector = -1
                    # pac.next_vector = -1
                    pygame.time.delay(1000000000)
                                    
        delta = clock.tick(fps) / 1000.0

        screen.fill((0,0,0))

        screen.blit(lab_img, (0,0))
        lab.draw_dots()
        # lab.draw_net(tile_size)

        pac.set_vector()
        pac.move()
        pac.next_frame()
        pac.draw()
        # pac.draw_array_pos(tile_size)

        red_ghost.move()
        red_ghost.next_frame()
        red_ghost.draw()

        blue_ghost.move()
        blue_ghost.next_frame()
        blue_ghost.draw()

        orange_ghost.move()
        orange_ghost.next_frame()
        orange_ghost.draw()

        pink_ghost.move()
        pink_ghost.next_frame()
        pink_ghost.draw()
        # red_ghost.draw_array_pos(tile_size)

        score += pac.dot_event()
        myFunc.blit_text("Счёт", (int(4*size_coeff), int(2*size_coeff)), (255,255,255), int(11*size_coeff))
        myFunc.blit_text(str(score), (int(4*size_coeff), int(14*size_coeff)), (255,255,255), int(9*size_coeff))

        pygame.display.flip()

        if lab.dots == 0:
            running = False