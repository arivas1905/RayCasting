import pygame
import math
import time

world = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 0, 3, 0, 3, 0, 3, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 3, 0, 0, 0, 3, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0, 3, 0, 3, 0, 3, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 0, 0, 0, 0, 5, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 0, 4, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 0, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
         [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]


# size of the world
# print(len(world))
# print(len(world[0]))


class vec:
    def __init__(self, x, y, dir):
        self.x = x
        self.y = y
        self.dir = dir


class point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


# create a player object, plr, at coordinates 12, 12 (the midpoint) with a direction is degrees of 0
plr = vec(12, 12, 0)

fov = 60

# how many steps the rendering will take before stopping. Lower numbers don't lag as much
render_dist = 10000
# Incremental distance a ray travels per step.
precision_dist = 0.01
# the more rays the more accurate and smoother appearance it gives for the raycasting
precision_angle = 0.5


# used to later determine if the ray hit an object

def ray_cast():
    euclidian_dists = []
    points_of_contact = []
    non_euclidian_dists = []
    non_euc_dist = 999999
    point_of_cont = (99999, 99999)

    angle = plr.dir - 0.5 * fov
    #write a while loop because range doesn't take float
    while angle < plr.dir + 0.5 * fov:
        # for angle in range(plr.dir - math.floor(0.5 * fov), plr.dir + math.floor(0.5 * fov), precision_angle):
        ray_hit = False
        dist_to_obj = -1
        dist_len = 999999
        # ray for raycasting
        look_vec = point(plr.x, plr.y)
        for i in range(render_dist):
            # floor will ensure to always check within the object it is within
            # if you are x = 3.45 and y = 5.64, the object coordinates will be at world[3][5]
            look_x = math.floor(look_vec.x)

            look_y = math.floor(look_vec.y)
            # ^ you floor these because you will be in a square
            if world[look_x][look_y] != 0:
                # when it equals 0 it's nothing or the "air"
                ray_hit = True
                dist_x = abs(plr.x - look_vec.x)
                dist_y = abs(plr.y - look_vec.y)
                dist_to_obj = point(dist_x, dist_y)
                # euclidian distance to wall
                dist_len = math.sqrt(dist_x * dist_x + dist_y * dist_y)
                #^ pythagoream theorem

                point_of_cont = (look_vec.x, look_vec.y)

                non_euc_dist = dist_y

                break;

            # sin and cos work in radians so convert to radians
            rad = math.radians(angle)

            # If you increased both look_vec.x and the look_vec.y by the precision, you would travel a distance greater than the precision
            # To prevent this use SOHCAHTOA to find what the legs of a triangle (x and y) would be if the hypotenuse was
            # the precision
            look_vec.x += math.cos(rad) * precision_dist
            look_vec.y -= math.sin(rad) * precision_dist
            # you put the negative since it's starting in the top left corner and makes y value already negative.

        euclidian_dists.append(dist_len)
        points_of_contact.append(point_of_cont)
        non_euclidian_dists.append(non_euc_dist)
        # if(ray_hit):
        # print(dist_to_obj.x, "/", dist_to_obj.y)
        angle += precision_angle
    return [euclidian_dists, points_of_contact, non_euclidian_dists]


# print(len(euclidian_dists))
pygame.init()
white = (255, 255, 255)
green = (0, 255, 0)
blue = (0, 0, 128)
black = (0, 0, 0)
red = (255, 0, 0)
display_surface = pygame.display.set_mode((400, 400))
pygame.display.set_caption('Drawing')

pygame.draw.polygon(display_surface, blue, [(146, 0), (291, 106), (236, 277), (56, 277), (0, 106)])
pygame.draw.rect(display_surface, black, (150, 300, 100, 50))

kup = False
kdown = False
kleft = False
kright = False

sm = False

while True:

    # iterate over the list of Event objects
    # that was returned by pygame.event.get() method.
    for event in pygame.event.get():

        # if event object type is QUIT
        # then quitting the pygame
        # and program both.
        if event.type == pygame.QUIT:
            # deactivates the pygame library
            pygame.quit()

            # quit the program.
            quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                kleft = True
            if event.key == pygame.K_RIGHT:
                kright = True
            if event.key == pygame.K_UP:
                kup = True

            if event.key == pygame.K_DOWN:
                kdown = True

            if event.key == pygame.K_SPACE:
                sm = True if not sm else False
            if event.key == pygame.K_ESCAPE:
                # deactivates the pygame library
                pygame.quit()

                # quit the program.
                quit()

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                kleft = False
            if event.key == pygame.K_RIGHT:
                kright = False
            if event.key == pygame.K_UP:
                kup = False
            if event.key == pygame.K_DOWN:
                kdown = False

    rad = math.radians(plr.dir)
    # print(f"rad {rad} | deg {math.degrees(rad)} | raw {plr.dir}")
    if kup:
        plr.y -= math.sin(rad) * 0.01
        plr.x += math.cos(rad) * 0.01
    if kdown:
        plr.y += math.sin(rad) * 0.01
        plr.x -= math.cos(rad) * 0.01
    if kleft:
        plr.dir -= 0.5
    if kright:
        plr.dir += 0.5
    # print("test")
    display_surface.fill(white)
    # 0.01 = how fast the player moves, 0.5 = how fast the angle moves
    data = ray_cast()

    euclidian_dists = data[0]
    rects_to_draw = len(euclidian_dists)
    rect_w = 400 / rects_to_draw
    rect_y = 200

    if sm:
        for i in range(rects_to_draw):
            rect_x = i * rect_w
            rect_h = 400 / euclidian_dists[i] if euclidian_dists[i] != 0 else 400
            pygame.draw.rect(display_surface, black, (rect_x, rect_y - 1, rect_w + 1, rect_h / 2))
            pygame.draw.rect(display_surface, black, (rect_x, rect_y - rect_h / 2, rect_w + 1, rect_h / 2))
    else:
        plr_relative_x = 400 / len(world) * plr.x
        plr_relative_y = 400 / len(world) * plr.y
        plr_relative_vec2 = (plr_relative_x, plr_relative_y)
        pygame.draw.circle(display_surface, red, plr_relative_vec2, 5)
        for i in data[1]:
            # print(i)
            end_vec2 = (400 / len(world) * i[0], 400 / len(world) * i[1])
            pygame.draw.line(display_surface, blue, plr_relative_vec2, end_vec2)

        square_side_len = 400 / len(world)
        for worldx in range(len(world)):
            for worldy in range(len(world[0])):
                if world[worldx][worldy] != 0:
                    pygame.draw.rect(display_surface, green, (
                    worldx * square_side_len, worldy * square_side_len, square_side_len, square_side_len))

    # print(plr.dir)

    # Draws the surface object to the screen.
    pygame.display.update()