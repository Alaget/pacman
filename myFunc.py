import pygame, math, os

def set_window(size, name):
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption(name)
    return screen
def set_window_mid_pos():
    os.environ['SDL_VIDEO_WINDOW_POS'] = "center"

font_path = "undertale-font-rus-eng.otf"
def blit_text(text, pos, color, size):
    screen = pygame.display.get_surface()
    font = pygame.font.Font(font_path, size)
    tt=font.render(text, True, color)
    screen.blit(tt, pos)
def get_size_text(text, size):
    font = pygame.font.Font(font_path, size)
    return font.size(text)


def any_key(running):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            running = False
    return running

def load_img(path, size_coefficient, color_key):
    std_img = pygame.image.load(path).convert()
    std_img.set_colorkey(color_key)
    w, h = std_img.get_size()
    normal_img = pygame.transform.scale(std_img, (w * size_coefficient,
                                            h * size_coefficient))
    return normal_img

def load_sprites(path_base, n, size_coefficient, color_key):
    sprites = []
    path_split = path_base.split(".")
    for i in range(n):
        path_sprite = path_split[0]+str(i+1)+"."+path_split[1]
        sprites.append(load_img(path_sprite, size_coefficient, color_key))
    return sprites

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def show_tile(pos, s_c, col=(255,0,0)):
    i, j = pos
    screen = pygame.display.get_surface()
    pygame.draw.rect(screen, col, ((j*8*s_c, i*8*s_c), (8*s_c, 8*s_c)))