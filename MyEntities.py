import pygame, myFunc

class Entity:
    def __init__(self, pos_i, pos_j, std_frames_move, lab, size_coeff):
        self.start_pos_i = pos_i
        self.start_pos_j = pos_j
        self.pos_i = pos_i
        self.pos_j = pos_j
        self.frames_move = std_frames_move * 1
        self.frame = 0
        self.vector = -1  # 1->right, 2->left, 3->down, 4->up
        self.lab = lab
        self.size_coeff = size_coeff

    def move(self):
        vector = self.vector
        frame = self.frame
        frames_speed = self.frames_move
        j = self.pos_j
        i = self.pos_i
        lab_m = self.lab.m
        if frame >= frames_speed-1:
            frame = 0
            if vector == 1:
                j += 1
                if j == lab_m:
                    j = -2
            elif vector == 2:
                j -= 1
                if j == -2:
                    j = lab_m
            elif vector == 3:
                i += 1
            elif vector == 4:
                i -= 1

        self.frame = frame
        self.pos_j = j
        self.pos_i = i

    def next_frame(self):

        vector = self.vector
        frame = self.frame
        frames_speed = self.frames_move
        pos_j = self.pos_j
        pos_i = self.pos_i
        lab_array = self.lab.array
        lab_n = self.lab.n
        lab_m = self.lab.m
        if vector == 1:
            if pos_j+1 >= lab_m or lab_array[pos_i][pos_j+1] != 1:
                frame += 1
            else:
                frame = frames_speed//2
        elif vector == 2:
            if pos_j-1 < 0 or lab_array[pos_i][pos_j-1] != 1:
                frame += 1
            else:
                frame = frames_speed//2
        elif vector == 3:
            if pos_i+1 >= lab_n or lab_array[pos_i+1][pos_j] != 1:
                frame += 1
            else:
                frame = frames_speed//2
        elif vector == 4:
            if pos_i-1 < 0 or lab_array[pos_i-1][pos_j] != 1:
                frame += 1
            else:
                frame = frames_speed//2
        self.frame = frame
    
    def draw_array_pos(self):
        screen = pygame.display.get_surface()
        pos_j = self.pos_j
        pos_i = self.pos_i
        tile_size = self.size_coeff
        pygame.draw.rect(screen, (255, 150, 0),
                         ((pos_j * tile_size, pos_i * tile_size), (tile_size, tile_size)))

    def restart(self):
        self.pos_i = self.start_pos_i
        self.pos_j = self.start_pos_j
        self.vector = -1
        self.frame = 0

    def num_sprite(self):
        frames_anim = self.frames_anim
        step = self.frames_move / frames_anim
        frame = self.frame
        for i in range(frames_anim):
            if i*step <= frame < (i+1)*step:
                return i
        return 0
    
class Pacman(Entity):
    def __init__(self, pos_i, pos_j, std_frames_move, lab, size_coeff):
        super().__init__(pos_i, pos_j, std_frames_move, lab, size_coeff)
        self.frames_move = std_frames_move * 1.2
        self.next_vector = -1
        self.frames_anim = 6  # ...1-5
        self.sprites = myFunc.load_sprites("sprites/pacman/pacman.png", self.frames_anim, size_coeff, (0, 0, 0))

    def set_vector(self):
        vec = self.vector
        next_vec = self.next_vector
        j = self.pos_j
        i = self.pos_i
        lab_array = self.lab.array
        if vec == -1 or (next_vec == vec or next_vec + vec == 3 or next_vec + vec == 7) or (
            (((next_vec == 4 and lab_array[i-1][j] != 1) or (
            next_vec == 3 and lab_array[i+1][j] != 1)) and 1 <= vec <= 2) or (
            ((next_vec == 1 and lab_array[i][j+1] != 1) or (
            next_vec == 2 and lab_array[i][j-1] != 1)) and 3 <= vec <= 4)):
            vec = next_vec
        self.vector = vec

    def draw(self):
        vector = self.vector
        frame = self.frame
        frames_anim = self.frames_anim
        frames_speed = self.frames_move
        pos_j = self.pos_j
        pos_i = self.pos_i
        size_coeff = self.size_coeff
        sprites = self.sprites

        screen = pygame.display.get_surface()

        if vector == 1:
            print(frames_anim, self.frames_move, frame, int(self.frames_move // frames_anim))
            sprite = pygame.transform.rotate(sprites[self.num_sprite()], 0)
            screen.blit(sprite, (((pos_j*8)-6.5+(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-2.5)*size_coeff))
        elif vector == 2:
            sprite = pygame.transform.rotate(sprites[self.num_sprite()], 180)
            screen.blit(sprite, (((pos_j*8)+1.5-(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-2.5)*size_coeff))
        elif vector == 3:
            sprite = pygame.transform.rotate(sprites[self.num_sprite()], -90)
            screen.blit(sprite, (((pos_j*8)-2.5)*size_coeff,
                            ((pos_i*8)-6.5+(4*2/frames_speed)*frame)*size_coeff))
        elif vector == 4:
            sprite = pygame.transform.rotate(sprites[self.num_sprite()], 90)
            screen.blit(sprite, (((pos_j*8)-2.5)*size_coeff,
                            ((pos_i*8)+1.5-(4*2/frames_speed)*frame)*size_coeff))
        else:
            sprite = pygame.transform.rotate(sprites[0], 0)
            screen.blit(sprite, (((pos_j*8)-6.5+(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-2.5)*size_coeff))

    def move(self):
        super().move()
        vec = self.vector
        j = self.pos_j
        m = self.lab.m
        if vec == -1 or 0 <= j <= m-1:
            self.set_vector()

    def dot_event(self):
        lab_array = self.lab.array
        lab_n = self.lab.n
        lab_m = self.lab.m
        pos_j = self.pos_j
        pos_i = self.pos_i
        if 0 <= pos_i <= lab_n-1 and 0 <= pos_j <= lab_m-1:
            if lab_array[pos_i][pos_j] == 2:
                lab_array[pos_i][pos_j] = 0
                self.lab.dots -= 1
                return 10
            elif lab_array[pos_i][pos_j] == 3:
                lab_array[pos_i][pos_j] = 0
                self.lab.dots -= 1
                return 50
        return 0

    def restart(self):
        super().restart()
        self.next_vector = -1

class Ghost(Entity):
    def __init__(self, pos_i, pos_j, std_frames_move, lab, size_coeff, path, pac):
        super().__init__(pos_i, pos_j, std_frames_move, lab, size_coeff)
        self.frames_move = std_frames_move * 1.67
        self.frames_anim = 2
        self.sprites_ghost = myFunc.load_sprites(path, self.frames_anim, size_coeff, (0, 0, 0))
        self.sprites_eyes = myFunc.load_sprites("sprites/ghosts/eyes.png", 4, size_coeff, (0, 0, 0))
        self.size_sprite = self.sprites_ghost[0].get_size()
        self.pac = pac

    def set_vector(self, target_i, target_j):
        vec = self.vector
        j = self.pos_j
        i = self.pos_i
        lab = self.lab.array
        n = self.lab.n
        m = self.lab.m
        t_i = target_i
        t_j = target_j

        ways = [1,2,3,4]
        for w in ways:
            if vec != w and (w + vec == 3 or w + vec == 7):
                ways.remove(w)
                break
        
        if j < m-1 and lab[i][j+1] == 1:
            if 1 in ways : ways.remove(1)
        if j > 0 and lab[i][j-1] == 1:
            if 2 in ways : ways.remove(2)
        if i < n-1 and lab[i+1][j] == 1:
            if 3 in ways : ways.remove(3)
        if i > 0 and lab[i-1][j] == 1:
            if 4 in ways : ways.remove(4)

        if len(ways) == 0:
            vec = ways[0]
        else:
            min_way = ways[0]
            min_dist = -1
            for w in ways:
                dist = 0
                if w==1:
                    dist = myFunc.distance((i, j+1), (t_i, t_j))
                elif w==2:
                    dist = myFunc.distance((i, j-1), (t_i, t_j))
                elif w==3:
                    dist = myFunc.distance((i+1, j), (t_i, t_j))
                elif w==4:
                    dist = myFunc.distance((i-1, j), (t_i, t_j))
                if min_dist == -1 or dist < min_dist:
                    min_way = w
                    min_dist = dist
            vec = min_way
        self.vector = vec

    def draw(self):
        vector = self.vector
        frame = self.frame
        frames_anim = self.frames_anim
        frames_speed = self.frames_move
        pos_j = self.pos_j
        pos_i = self.pos_i
        size_coeff = self.size_coeff
        sprites_ghost = self.sprites_ghost
        sprites_eyes = self.sprites_eyes

        screen = pygame.display.get_surface()

        if vector == 1:
            sprite_ghost = pygame.transform.rotate(sprites_ghost[self.num_sprite()], 0)
            screen.blit(sprite_ghost, (((pos_j*8)-5.5+(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-3)*size_coeff))
            screen.blit(sprites_eyes[0], (((pos_j*8)-5.5+(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-3)*size_coeff))
        elif vector == 2:
            sprite_ghost = pygame.transform.rotate(sprites_ghost[self.num_sprite()], 0)
            screen.blit(sprite_ghost, (((pos_j*8)+0.5-(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-3)*size_coeff))
            screen.blit(sprites_eyes[1], (((pos_j*8)+0.5-(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-3)*size_coeff))
        elif vector == 3:
            sprite_ghost = pygame.transform.rotate(sprites_ghost[self.num_sprite()], 0)
            screen.blit(sprite_ghost, (((pos_j*8)-3)*size_coeff,
                            ((pos_i*8)-5.5+(4*2/frames_speed)*frame)*size_coeff))
            screen.blit(sprites_eyes[2], (((pos_j*8)-3)*size_coeff,
                            ((pos_i*8)-5.5+(4*2/frames_speed)*frame)*size_coeff))
        elif vector == 4:
            sprite_ghost = pygame.transform.rotate(sprites_ghost[self.num_sprite()], 0)
            screen.blit(sprite_ghost, (((pos_j*8)-3)*size_coeff,
                            ((pos_i*8)+0.5-(4*2/frames_speed)*frame)*size_coeff))
            screen.blit(sprites_eyes[3], (((pos_j*8)-3)*size_coeff,
                            ((pos_i*8)+0.5-(4*2/frames_speed)*frame)*size_coeff))
        else:
            sprite_ghost = pygame.transform.rotate(sprites_ghost[self.num_sprite()], 0)
            screen.blit(sprite_ghost, (((pos_j*8)-5.5+(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-3)*size_coeff))
            screen.blit(sprites_eyes[0], (((pos_j*8)-5.5+(4*2/frames_speed)*frame)*size_coeff,
                            ((pos_i*8)-3)*size_coeff))

    def move(self, target_i, target_j):
        start_i = self.pos_i
        start_j = self.pos_j
        super().move()
        vec = self.vector
        i = self.pos_i
        j = self.pos_j
        m = self.lab.m
        if (vec == -1 or start_i != i or start_j != j) and (
            0 <= j <= m-1):
            self.set_vector(target_i, target_j)

    def damage_event(self):
        pac_i = self.pac.pos_i
        pac_j = self.pac.pos_j
        i = self.pos_i
        j = self.pos_j
        if pac_i == i and pac_j == j:
            return True
        return False


    