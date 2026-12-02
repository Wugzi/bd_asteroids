import pygame  
import constants  

def create_gradient(width, height, start_color, end_color, vertical=True):  
    width = max(1, width)  
    height = max(1, height) 

    size = (1, 2) if vertical else (2, 1)  
    tiny_surf = pygame.Surface(size)  

    tiny_surf.set_at((0, 0), start_color) 
    tiny_surf.set_at((0, 1) if vertical else (1, 0), end_color) 

    
    return pygame.transform.smoothscale(tiny_surf, (width, height))


def update_top_bar(screen_width, screen_height):  
    bar_width = screen_width 
    bar_height = int(screen_height * 0.05) 

    rect = pygame.Rect(0, 0, bar_width, bar_height)  
    surf = create_gradient(bar_width, bar_height, constants.GRADIENT_TOP_COLOR, constants.GRADIENT_BOTTOM_COLOR)  
    return rect, surf  

