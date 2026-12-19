import pygame, myFunc, MyLabyrinth, MyEntities, mySaveResults

def game(num_level):
    fps = 80
    std_speed_tile_in_sec = 11
    std_frames_move = fps / std_speed_tile_in_sec
    clock = pygame.time.Clock()
    
    size_coeff = 2.5
    tile_size = 8 * size_coeff

    lab = MyLabyrinth.Labyrinth(size_coeff)
    entities_pos = lab.set_array(f"levels/level{num_level}.txt")
    scr_size = [lab.m*tile_size, lab.n*tile_size]
    name = f"{num_level} уровень"
    screen = myFunc.set_window(scr_size, name)
    lab_img = lab.return_lab_img()    

    pac_i, pac_j = entities_pos[0]
    pac = MyEntities.Pacman(pac_i, pac_j, std_frames_move, lab, size_coeff)

    # углы: [4, 26], [4, 1], [31, 26], [31, 1],
    ghosts_config = [{"path": "red.png", "start_pos": entities_pos[1], "tactic": MyEntities.tactic_chase, "partner_ind": None},
                      {"path": "pink.png", "start_pos": entities_pos[2], "tactic": MyEntities.tactic_foresight, "partner_ind": None},
                      {"path": "blue.png", "start_pos": entities_pos[3], "tactic": MyEntities.tactic_teamwork, "partner_ind": 0},
                      {"path": "orange.png", "start_pos": entities_pos[4], "tactic": MyEntities.tactic_distance, "partner_ind": None}]
    ghosts = MyEntities.Ghosts(ghosts_config, "sprites/ghosts/", std_frames_move, lab, size_coeff, pac)

    lives = 2
    score = 0

    start_round = True
    running = True
    while running:
        if start_round:
            start_round = False
            screen.blit(lab_img, (0,0))
            lab.draw_dots()
            pac.draw()
            ghosts.draw()
            myFunc.blit_text("Готовся!", (pac.pos_j*8*size_coeff-40*size_coeff,pac.pos_i*8*size_coeff), 
                             (255, 255, 0), int(7*size_coeff))
            pygame.display.flip()
            pygame.time.delay(1300)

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
                    running = False
                elif event.key == pygame.K_p:
                    while myFunc.any_key(True) : pass
                                    
        delta = clock.tick(fps) / 1000.0

        screen.fill((0,0,0))

        screen.blit(lab_img, (0,0))
        lab.draw_dots()
        # lab.draw_net()

        pac.next_frame()
        pac.move() 
        pac.draw()
        # pac.draw_array_pos()

        ghosts.next_frame()
        ghosts.move()
        ghosts.draw()
        ghosts.time_events()
        # ghosts.draw_array_pos()

        ghost_i = ghosts.collision_event()
        ghost_strick = 0
        if ghost_i != -1:
            ghost = ghosts.ghosts[ghost_i]
            if ghost.state == 0:
                lives -= 1
                pac.restart()
                ghosts.restart()
                start_round = True
            elif ghost.state == 1:
                ghost.state = 2
                ghost_strick += 1
                score += 2**ghost_strick * 100

        dot_type = pac.dot_event()
        if dot_type != 0:
            if dot_type == 2:
                score += 10
            elif dot_type == 3:
                score += 50
                ghost_strick *= 0
                ghosts.set_afraid()

        myFunc.blit_text("Счёт", (4, int(2*size_coeff)), (255,255,255), int(11*size_coeff))
        myFunc.blit_text(str(score), (4, int(14*size_coeff)), (255,255,255), int(9*size_coeff))

        for i in range(lives):
            life_img = myFunc.load_img("sprites/pacman/pacman3.png", size_coeff, (0,0,0))
            screen.blit(life_img, (i*13*size_coeff, scr_size[1]-13*size_coeff))

        if lab.dots == 0 or lives < 0:
            running = False
        pygame.display.flip()

    mySaveResults.save_results(score, num_level)
