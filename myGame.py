import pygame, myFunc, MyLabyrinth, MyEntities

def game():
    fps = 60
    std_speed_tile_in_sec = 11
    std_frames_move = fps // std_speed_tile_in_sec
    clock = pygame.time.Clock()
    
    size_coeff = 2.5

    std_tile_size = 8
    tile_size = std_tile_size * size_coeff

    lab = MyLabyrinth.Labyrinth("level1.txt")
    scr_size = [lab.m*tile_size, lab.n*tile_size]
    screen = pygame.display.set_mode(scr_size)
    lab_img = lab.return_lab_img(tile_size, size_coeff)    

    pac = MyEntities.Pacman(20, 14, std_frames_move, lab, size_coeff)
    red_ghost = MyEntities.Ghost(20, 16, std_frames_move, lab, size_coeff, "sprites/ghosts/red.png", pac)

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
                    pac.vector = -1
                    pac.next_vector = -1
                                    
        delta = clock.tick(fps) / 1000.0

        screen.fill((0,0,0))

        screen.blit(lab_img, (0,0))
        lab.draw_dots(tile_size, size_coeff)
        # lab.draw_net(tile_size)

        pac.set_vector()
        pac.move()
        pac.next_frame()
        pac.draw(std_tile_size, size_coeff)
        # pac.draw_array_pos(tile_size)

        red_ghost.move()
        red_ghost.next_frame()
        red_ghost.draw(std_tile_size, size_coeff)
        # red_ghost.draw_array_pos(tile_size)

        score += pac.dot_event()
        myFunc.blit_text("Счёт", (int(4*size_coeff), int(2*size_coeff)), (255,255,255), int(11*size_coeff))
        myFunc.blit_text(str(score), (int(4*size_coeff), int(14*size_coeff)), (255,255,255), int(9*size_coeff))

        pygame.display.flip()

        if lab.dots == 0:
            running = False