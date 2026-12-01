import pygame  # Import the Pygame library to access graphics, windowing, and event modules
import constants  # Import a custom module containing game constants like screen dimensions and colors

def create_gradient(width, height, start_color, end_color, vertical=True):  # Define a helper function to generate a smooth gradient Surface
    width = max(1, width)  # Clamp width to at least 1px; minimizing a window can pass 0, which causes smoothscale() to crash
    height = max(1, height)  # Clamp height to at least 1px for the same crash-prevention reason

    size = (1, 2) if vertical else (2, 1)  # Choose a 1x2 pixel grid for a top-to-bottom gradient, or 2x1 for left-to-right
    tiny_surf = pygame.Surface(size)  # Allocate a tiny off-screen image Surface in memory with those exact pixel dimensions

    tiny_surf.set_at((0, 0), start_color)  # Paint the first pixel (top or left) with the starting RGB color tuple
    tiny_surf.set_at((0, 1) if vertical else (1, 0), end_color)  # Paint the second pixel (bottom or right) with the ending RGB color tuple

    # Stretch the 2-pixel Surface to (width, height) using bilinear interpolation in C, smoothly blending the colors across all pixels
    return pygame.transform.smoothscale(tiny_surf, (width, height))


def update_top_bar(screen_width, screen_height):  # Define a function to recalculate the bar's geometry and texture when dimensions change
    bar_width = screen_width  # Set the rectangle's width to 100% of the current window width
    bar_height = int(screen_height * 0.05)  # Calculate 20% (1/5) of the window height and cast to an integer since pixels cannot be fractional

    rect = pygame.Rect(0, 0, bar_width, bar_height)  # Create a Rect object positioned at the top-left corner (0, 0) with the new dimensions
    surf = create_gradient(bar_width, bar_height, constants.GRADIENT_TOP_COLOR, constants.GRADIENT_BOTTOM_COLOR)  # Generate a matching blue-to-pink gradient Surface of the exact same size
    return rect, surf  # Return both the layout Rect and the rendered gradient Surface as a tuple


# Unpack the initial window width and height using '*' and generate the starting Rect and gradient Surface before the loop begins
# top_rect, gradient_surf = update_top_bar(*screen.get_size())
# gradient_surf.set_alpha(128)

# running = True  # Set a boolean flag to keep the main application loop active
# while running:  # Start the main game/app loop, which executes once per frame
#     for event in pygame.event.get():  # Poll and drain all user/OS input events from the event queue since the last frame
#         if event.type == pygame.QUIT:  # Check if the user clicked the window's close ('X') button
#             running = False  # Set the loop flag to False so the while loop exits cleanly after this frame

#         elif event.type == pygame.VIDEORESIZE:  # Check if the user dragged the window borders or maximized/restored the window
#             # Recalculate the Rect and re-render the gradient Surface using the new width (event.w) and height (event.h) supplied by the event
#             top_rect, gradient_surf = update_top_bar(event.w, event.h)

#     screen.fill((30, 30, 30))  # Clear the entire screen buffer with a dark gray color to erase pixels from the previous frame

#     screen.blit(gradient_surf, top_rect)  # Copy (blit) the pre-rendered gradient Surface onto the screen at top_rect's (x, y) coordinates

#     pygame.display.flip()  # Swap the off-screen back buffer to the visible monitor display so all drawn changes appear at once

# # pygame.quit()  # Uninitialize all Pygame modules and safely close the OS window once the loop finishes