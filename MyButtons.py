import pygame, myFunc

class Buttons:
    def __init__(self):
        self.buttons = []
    def show_buttons(self):
        for button in self.buttons:
            button.show()
    def get_down_button(self, mx, my):
        for button in self.buttons:
            (x, y) = button.pos
            (size_x, size_y) = button.size
            if (x <= mx <= size_x + x) and (
                y <= my <= size_y + y):
                return button.text
        return None
    def set_focus(self, mx, my):
        for button in self.buttons:
            (x, y) = button.pos
            (size_x, size_y) = button.size
            if (x <= mx <= size_x + x) and (
                y <= my <= size_y + y):
                button.focus = True
            else:
                button.focus = False
    def add_button(self, pos, size, color, text, color_text):
        self.buttons.append(self.Button(pos, size, color, text, color_text))
    def add_vert_list_buttons(self, pos, size, dist, color, texts, color_text):
        n_buttons = len(texts)
        size_button = [size[0],(size[1]-(n_buttons-1)*dist)//n_buttons]
        for i in range(n_buttons):
            pos_button = [pos[0], pos[1]+(size_button[1]+dist)*i]
            self.buttons.append(self.Button(pos_button, size_button, color, texts[i], color_text))
    class Button:
        def __init__(self, pos, size, color, text, color_text):
            self.pos = pos
            self.size = size
            self.color = color 
            self.text = text
            self.color_text = color_text
            self.focus = False
        def show(self):
            screen = pygame.display.get_surface()
            if type(screen) == pygame.Surface:
                color = self.color
                color_border = list(map(lambda x:x-10, color))
                if self.focus:
                    def light(x):
                        if x+50 <= 255:return x+50
                        return 255
                    color = list(map(light, color))
                    color_border = list(map(light, color_border))
                pygame.draw.rect(screen, color, (self.pos, self.size), 0, 4)
                pygame.draw.rect(screen, color_border, (self.pos, self.size), 6, 4)
            size_chars = myFunc.get_size_text(self.text, 20)
            size_text = min(int((self.size[0] / size_chars[0]) * 17), int((self.size[1] / size_chars[1]) * 17))
            pos_text = (self.pos[0]+(self.size[0] - myFunc.get_size_text(self.text, size_text)[0])//2,
                        self.pos[1]+(self.size[1] - myFunc.get_size_text(self.text, size_text)[1])//2)
            myFunc.blit_text(self.text, pos_text, self.color_text, size_text)