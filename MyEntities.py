import pygame, myFunc, random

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
        lab_n = self.lab.n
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
                if i == lab_n:
                    i = -2
            elif vector == 4:
                i -= 1
                if i == -2:
                    i = lab_n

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
            if pos_j+1 >= lab_m or (lab_array[pos_i][pos_j+1] != 1 and lab_array[pos_i][pos_j+1] != 5):
                frame += 1
            else:
                frame = frames_speed//2
        elif vector == 2:
            if pos_j-1 < 0 or (lab_array[pos_i][pos_j-1] != 1 and lab_array[pos_i][pos_j-1] != 5):
                frame += 1
            else:
                frame = frames_speed//2
        elif vector == 3:
            if pos_i+1 >= lab_n or (lab_array[pos_i+1][pos_j] != 1 and lab_array[pos_i+1][pos_j] != 5):
                frame += 1
            else:
                frame = frames_speed//2
        elif vector == 4:
            if pos_i-1 < 0 or (lab_array[pos_i-1][pos_j] != 1 and lab_array[pos_i-1][pos_j] != 5):
                frame += 1
            else:
                frame = frames_speed//2
        self.frame = frame
    
    def draw_array_pos(self):
        myFunc.show_tile((self.pos_i, self.pos_j), self.size_coeff)

    def restart(self):
        self.pos_i = self.start_pos_i
        self.pos_j = self.start_pos_j
        self.vector = -1
        self.frame = 0

    def num_sprite(self, frames_anim):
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
            (((next_vec == 4 and lab_array[i-1][j] != 1 and lab_array[i-1][j] != 5) or (
            next_vec == 3 and lab_array[i+1][j] != 1 and lab_array[i+1][j] != 5)) and 1 <= vec <= 2) or (
            ((next_vec == 1 and lab_array[i][j+1] != 1 and lab_array[i][j+1] != 5) or (
            next_vec == 2 and lab_array[i][j-1] != 1 and lab_array[i][j-1] != 5)) and 3 <= vec <= 4)):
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

        num_sprite = self.num_sprite(frames_anim)
        frame_sprite_shift = (4*2/frames_speed)*frame
        angle = 0
        pos_std_x = (pos_j*8)-2.5
        pos_std_y = (pos_i*8)-2.5
        if vector == 1:
            pos_std_x = pos_std_x-4.5+frame_sprite_shift
        elif vector == 2:
            angle = 180
            pos_std_x = pos_std_x+4.5-frame_sprite_shift
        elif vector == 3:
            angle = -90
            pos_std_y = pos_std_y-4.5+frame_sprite_shift
        elif vector == 4:
            angle = 90
            pos_std_y = pos_std_y+4.5-frame_sprite_shift
        else:
            num_sprite = 0
            pos_std_x = pos_std_x-4.5-frame_sprite_shift
        sprite = sprites[num_sprite]
        sprite_rotated = pygame.transform.rotate(sprite, angle)
        screen.blit(sprite_rotated, (pos_std_x*size_coeff, pos_std_y*size_coeff))

    def move(self):
        super().move()
        vec = self.vector
        j = self.pos_j
        i = self.pos_i
        m = self.lab.m
        n = self.lab.n
        if vec == -1 or (0 <= j <= m-1 and 0 <= i <= n-1):
            self.set_vector()

    def dot_event(self):
        lab_array = self.lab.array
        lab_n = self.lab.n
        lab_m = self.lab.m
        pos_j = self.pos_j
        pos_i = self.pos_i
        dot = 0
        if 0 <= pos_i <= lab_n-1 and 0 <= pos_j <= lab_m-1:
            if lab_array[pos_i][pos_j] != 0:
                if lab_array[pos_i][pos_j] == 2:
                    dot = 2
                elif lab_array[pos_i][pos_j] == 3:
                    dot = 3
                lab_array[pos_i][pos_j] = 0
                self.lab.dots -= 1
        return dot

    def restart(self):
        super().restart()
        self.next_vector = -1

class Ghost(Entity):
    def __init__(self, pos_i, pos_j, std_frames_move, lab, size_coeff, path, tactic, pac, partner=None):
        super().__init__(pos_i, pos_j, std_frames_move, lab, size_coeff)
        self.frames_move = std_frames_move * 1.67
        self.frames_anim_ghost = 2
        self.sprites_ghost = myFunc.load_sprites(path, self.frames_anim_ghost, size_coeff, (0, 0, 0))
        self.sprites_eyes = myFunc.load_sprites("sprites/ghosts/eyes.png", 4, size_coeff, (0, 0, 0))
        self.sprites_afraid = myFunc.load_sprites("sprites/ghosts/afraid.png", self.frames_anim_ghost, size_coeff, (0, 0, 0))
        self.size_sprite = self.sprites_ghost[0].get_size()
        self.tactic = tactic
        self.partner = partner
        self.pac = pac
        self.state = 0
        self.tick = pygame.time.get_ticks()
        self.run_timer = False
        self.frame = self.frames_move*0.8

    def set_vector(self, target_pos):
        vec = self.vector
        j = self.pos_j
        i = self.pos_i
        lab = self.lab.array
        n = self.lab.n
        m = self.lab.m
        t_i ,t_j = target_pos
        state = self.state

        ways = [1,2,3,4]
        for w in ways:
            if vec != w and (w + vec == 3 or w + vec == 7):
                ways.remove(w)
                break

        h_p_i1, h_p_j1, h_p_i2, h_p_j2 = self.lab.ghost_house_pos
        gh_in_house = h_p_i1 <= i <= h_p_i2 and h_p_j1 <= j <= h_p_j2
        if j < m-1 and (lab[i][j+1] == 1 or (lab[i][j+1] == 5 and not gh_in_house and state != 2)):
            if 1 in ways : ways.remove(1)
        if j > 0 and (lab[i][j-1] == 1 or (lab[i][j-1] == 5 and not gh_in_house and state != 2)):
            if 2 in ways : ways.remove(2)
        if i < n-1 and (lab[i+1][j] == 1 or (lab[i+1][j] == 5 and not gh_in_house and state != 2)):
            if 3 in ways : ways.remove(3)
        if i > 0 and (lab[i-1][j] == 1 or (lab[i-1][j] == 5 and not gh_in_house and state != 2)):
            if 4 in ways : ways.remove(4)

        if len(ways) == 1:
            vec = ways[0]
        elif state == 1:
            vec = ways[random.randrange(0, len(ways), 1)]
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
        frames_anim_gh = self.frames_anim_ghost
        frames_speed = self.frames_move
        pos_j = self.pos_j
        pos_i = self.pos_i
        size_coeff = self.size_coeff
        sprites_gh = self.sprites_ghost
        sprites_eyes = self.sprites_eyes
        sprites_afraid = self.sprites_afraid
        state = self.state

        screen = pygame.display.get_surface()

        num_sprite_gh = self.num_sprite(frames_anim_gh)
        frame_sprite_shift = (4*2/frames_speed)*frame
        pos_std_x = (pos_j*8)-3
        pos_std_y = (pos_i*8)-3
        num_sprite_eyes = 0
        if vector == 1:
            pos_std_x = pos_std_x-2.5+frame_sprite_shift
        elif vector == 2:
            pos_std_x = pos_std_x+2.5-frame_sprite_shift
            num_sprite_eyes = 1
        elif vector == 3:
            pos_std_y = pos_std_y-2.5+frame_sprite_shift
            num_sprite_eyes = 2
        elif vector == 4:
            pos_std_y = pos_std_y+2.5-frame_sprite_shift
            num_sprite_eyes = 3
        else:
            pos_std_x = pos_std_x-2.5+frame_sprite_shift
        sprite_ghost = sprites_gh[num_sprite_gh]
        if state == 1:
            sprite_ghost = sprites_afraid[num_sprite_gh]
        if state != 2:
            screen.blit(sprite_ghost, (pos_std_x*size_coeff, pos_std_y*size_coeff))
        if state != 1:
            sprite_eyes = sprites_eyes[num_sprite_eyes]
            screen.blit(sprite_eyes, (pos_std_x*size_coeff, pos_std_y*size_coeff))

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

    def move(self):
        start_i = self.pos_i
        start_j = self.pos_j
        super().move()
        vec = self.vector
        i = self.pos_i
        j = self.pos_j
        m = self.lab.m
        tactic = self.tactic
        h_p_i1, h_p_j1, h_p_i2, h_p_j2 = self.lab.ghost_house_pos
        gh_in_house = h_p_i1 <= i <= h_p_i2 and h_p_j1 <= j <= h_p_j2
        state = self.state
        if (vec == -1 or start_i != i or start_j != j) and (
            0 <= j <= m-1):
            if state == 2:
                if self.lab.house_mid[0] == i and self.lab.house_mid[1] == j:
                    self.state = 0
                else:
                    self.set_vector(self.lab.house_mid)
            elif gh_in_house:
                self.set_vector(self.lab.door_exit)
            else:
                self.set_vector(tactic(self))

    def collision_event(self):
        pac_i = self.pac.pos_i
        pac_j = self.pac.pos_j
        i = self.pos_i
        j = self.pos_j
        if pac_i == i and pac_j == j:
            return True 
        return False

    def restart(self):
        super().restart()
        self.state = 0
        self.run_timer = False
        self.frame = self.frames_move*0.8

    def time_events(self):
        if self.state == 1:
            if not self.run_timer:
                self.tick = pygame.time.get_ticks()
                self.run_timer = True
            self.dt = pygame.time.get_ticks() - self.tick
            if self.dt >= 5000:
                self.state = 0
                self.run_timer = False

class Ghosts:
    def __init__(self, ghosts_config, path_base, std_frames_move, lab, size_coeff, pac):
        self.n = len(ghosts_config)
        self.ghosts = []
        for i in range(self.n):
            pos_i, pos_j = ghosts_config[i]["start_pos"]
            path = path_base + ghosts_config[i]["path"]
            tactic = ghosts_config[i]["tactic"]
            partner = None
            partner_ind = ghosts_config[i]["partner_ind"]
            if partner_ind != None:
                partner = self.ghosts[partner_ind]
            ghost = Ghost(pos_i, pos_j, std_frames_move, lab, size_coeff, path, tactic, pac, partner)
            self.ghosts.append(ghost)

    def next_frame(self):
        for ghost in self.ghosts: ghost.next_frame()

    def move(self):
        for ghost in self.ghosts: ghost.move()  
    
    def draw(self):
        for ghost in self.ghosts: ghost.draw()

    def collision_event(self):
        for i, ghost in enumerate(self.ghosts):
            if ghost.collision_event():
                return i
        return -1

    def restart(self):
        for ghost in self.ghosts: ghost.restart()

    def set_afraid(self):
        for ghost in self.ghosts:
            if ghost.state == 0:
                ghost.state = 1
            ghost.run_timer = False

    def time_events(self):
        for ghost in self.ghosts: ghost.time_events()

    def draw_array_pos(self):
        for ghost in self.ghosts: ghost.draw_array_pos()

def tactic_chase(self):
    return self.pac.pos_i, self.pac.pos_j

def tactic_foresight(self):
    targ_i = self.pac.pos_i
    targ_j = self.pac.pos_j
    pac_vect = self.pac.vector
    if pac_vect == 1:
        targ_j += 4
    elif pac_vect == 2:
        targ_j -= 4
    elif pac_vect == 3:
        targ_i += 4
    elif pac_vect == 4:
        targ_i -= 4
    return targ_i, targ_i

def tactic_teamwork(self):
    opor_i = self.pac.pos_i
    opor_j = self.pac.pos_j
    pac_vect = self.pac.vector
    partner = self.partner
    if pac_vect == 1:
        opor_j += 2
    elif pac_vect == 2:
        opor_j -= 2
    elif pac_vect == 3:
        opor_i += 2
    elif pac_vect == 4:
        opor_i -= 2
    t_i = partner.pos_i - (partner.pos_i - opor_i)*2
    t_j = partner.pos_j - (partner.pos_j - opor_j)*2
    return t_i, t_j

def tactic_distance(self):
    if myFunc.distance((self.pos_j, self.pos_i), (self.pac.pos_j, self.pac.pos_i)) < 8:
        return 31, 1
    return self.pac.pos_i, self.pac.pos_j