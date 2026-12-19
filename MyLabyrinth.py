import pygame, myFunc

class Labyrinth:
    def __init__(self, size_coeff):
        self.size_coeff = size_coeff

    def set_array(self, path):
        lab_file = open(path, "r")
        first_line = lab_file.readline().split()
        n = int(first_line[1])
        m = int(first_line[0])
        array = []
        dots = 0
        for i in range(n):
            array.append([])
            array[i] = lab_file.readline().split()
            for j in range(m):
                array[i][j] = int(array[i][j])
                if 2 <= array[i][j] <= 3:
                    dots += 1
        entities_pos = lab_file.readline().split(';')
        for i in range(len(entities_pos)):
            entities_pos[i] = entities_pos[i].split()
            for j in range(2):
                entities_pos[i][j] = int(entities_pos[i][j])
        self.ghost_house_pos = lab_file.readline().split()  # i1, j1, i2, j2
        for i in range(4):
            self.ghost_house_pos[i] = int(self.ghost_house_pos[i])
        self.door_exit = lab_file.readline().split()
        for i in range(2):
            self.door_exit[i] = int(self.door_exit[i])
        self.house_mid = ((self.ghost_house_pos[2]+self.ghost_house_pos[0])//2,
                          (self.ghost_house_pos[3]+self.ghost_house_pos[1])//2)
        lab_file.close()
        self.array = array
        self.n = n
        self.m = m
        self.dots = dots

        return entities_pos

    def return_lab_img(self):
        array = self.array
        n, m = self.n, self.m
        size_coeff = self.size_coeff
        tile_size = 8 * size_coeff

        w_corner = myFunc.load_img("sprites/walls/corner.png", size_coeff, (255,255,255))
        w_down = myFunc.load_img("sprites/walls/down.png", size_coeff, (255,255,255))
        w_door = myFunc.load_img("sprites/walls/door.png", size_coeff, (255, 255, 255))
        # w_up = load_img("sprites/walls/up.png", size_coefficient, (255,255,255))

        screen = pygame.display.get_surface()
        screen.fill((0,0,0))

        for i in range(n):
            for j in range(m):
                if array[i][j] == 1 or array[i][j] == 5:
                    left = False
                    right = False
                    up = False
                    down = False
                    if (i != 0 and (array[i-1][j] == 1 or array[i-1][j] == 5)):
                        up = True
                    if (j != 0 and (array[i][j-1] == 1 or array[i][j-1] == 5)):
                        left = True
                    if (i != n-1 and (array[i+1][j] == 1 or array[i+1][j] == 5)):
                        down = True
                    if (j != m-1 and (array[i][j+1] == 1 or array[i][j+1] == 5)):
                        right = True
                    ul = False
                    ur = False
                    dl = False
                    dr = False
                    if (i != 0 and j != 0 and (array[i-1][j-1] == 1 or array[i-1][j-1] == 5)):
                        ul = True
                    if (i != 0 and j != m-1 and (array[i-1][j+1] == 1 or array[i-1][j+1] == 5)):
                        ur = True
                    if (i != n-1 and j != 0 and (array[i+1][j-1] == 1 or array[i+1][j-1] == 5)):
                        dl = True
                    if (i != n-1 and j != m-1 and (array[i+1][j+1] == 1 or array[i+1][j+1] == 5)):
                        dr = True

                    if left and up and ((not dr and not down and not right) or (not ul)):
                        screen.blit(pygame.transform.flip(w_corner, False, False), (j*tile_size, i*tile_size))
                    if right and up and ((not dl and not left and not down) or (not ur)):
                        screen.blit(pygame.transform.flip(w_corner, True, False), (j*tile_size, i*tile_size))
                    if left and down and ((not ur and not up and not right) or (not dl)):
                        screen.blit(pygame.transform.flip(w_corner, False, True), (j*tile_size, i*tile_size))
                    if right and down and ((not ul and not up and not left) or (not dr)):
                        screen.blit(pygame.transform.flip(w_corner, True, True), (j*tile_size, i*tile_size))


                    wall = w_down
                    if array[i][j] == 5:
                        wall = w_door
                    if (left or j == 0) and (right or j == m-1):
                        if (not down and up and (i != n-1 and (ur and ul))) or (
                            (i == 0 and not down) or (not(up or down) and (array[i-1][j] == 0 or array[i-1][j] == 5))):
                            screen.blit(pygame.transform.rotate(wall, 0), (j*tile_size, i*tile_size))
                            # if (not(up) and lab_array[i-1][j] == 5):
                            #     screen.blit(pygame.transform.rotate(w_up, 0), (j*tile_size, i*tile_size))
                        elif (not up and down and (i != 0 and (dl and dr))) or (
                            (i == n-1 and not up) or (not(up or down) and (array[i+1][j] == 0 or array[i+1][j] == 5))):
                            screen.blit(pygame.transform.rotate(wall, 180), (j*tile_size, i*tile_size))
                            # if (not(down) and lab_array[i+1][j] == 5):
                            #     screen.blit(pygame.transform.rotate(w_up, 180), (j*tile_size, i*tile_size))
                    if (up or i == 0) and (down or i == n-1):
                        if (not left and right and j != 0) or (
                            (j == m-1 and not left) or (not(right or left) and (array[i][j-1] == 0 or array[i][j-1] == 5))):
                            screen.blit(pygame.transform.rotate(wall, 90), (j*tile_size, i*tile_size))
                            # if (not(right) and lab_array[i][j-1] == 5):
                            #     screen.blit(pygame.transform.rotate(w_up, 90), (j*tile_size, i*tile_size))
                        elif (not right and left and j != m-1) or (
                            (j == 0 and not right) or (not(right or left) and (array[i][j+1] == 0 or array[i][j+1] == 5))):
                            screen.blit(pygame.transform.rotate(wall, -90), (j*tile_size, i*tile_size))
                            # if (not(left) and lab_array[i][j+1] == 5):
                            #     screen.blit(pygame.transform.rotate(w_up, -90), (j*tile_size, i*tile_size))

        return screen.copy()

    def draw_net(self):
        n, m = self.n, self.m
        tile_size = 8 * self.size_coeff
        screen = pygame.display.get_surface()
        for i in range(n):
            for j in range(m):
                pygame.draw.rect(screen, (100,100,100), ((j*tile_size, i*tile_size), (tile_size, tile_size)), 1)

    def draw_dots(self):
        array = self.array
        n, m = self.n, self.m
        size_coeff = self.size_coeff
        tile_size = 8*size_coeff
        dot = myFunc.load_img("sprites/dots/dot.png", size_coeff, (0,0,0))
        dot_charge = myFunc.load_img("sprites/dots/dot_charge.png", size_coeff, (0, 0, 0))
        screen = pygame.display.get_surface()
        for i in range(n):
            for j in range(m):
                if array[i][j] == 2:
                    screen.blit(dot, (j * tile_size, i * tile_size))
                if array[i][j] == 3:
                    screen.blit(dot_charge, (j * tile_size, i * tile_size))

    def restart(self):
        self.set_array(self.path)