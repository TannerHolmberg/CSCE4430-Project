import pygame
import random
import math
import sys

# Simulation constants
DT = 0.016
K = 0.8
C = 0.02
NONLIN = 0.15
WIDTH, HEIGHT = 800, 600

class Particle:
    __slots__ = ("x","y","vx","vy","m","color")
    def __init__(self, x, y, vx, vy, m=1.0):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.m = m
        self.color = (random.randint(50,255), random.randint(50,255), random.randint(50,255))

    def update(self):
        ax = -(K * (self.x - WIDTH*0.5)) - C*self.vx + NONLIN*math.sin(self.y*0.01)
        ay = -(K * (self.y - HEIGHT*0.5)) - C*self.vy + NONLIN*math.cos(self.x*0.01)
        self.vx += ax*DT
        self.vy += ay*DT
        self.x  += self.vx*DT
        self.y  += self.vy*DT
        self.x %= WIDTH
        self.y %= HEIGHT

def run():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("OOP Particles")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24)

    particles = []
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fps = clock.get_fps()

        # keep adding until fps drops to ~60
        if fps >= 60 or len(particles) == 0:
            for _ in range(100):
                particles.append(Particle(
                    random.random()*WIDTH,
                    random.random()*HEIGHT,
                    random.uniform(-1,1),
                    random.uniform(-1,1)
                ))

        # Update all particles
        for p in particles:
            p.update()

        # Draw
        screen.fill((0,0,0))
        for p in particles:
            pygame.draw.circle(screen, p.color, (int(p.x), int(p.y)), 2)

        text = font.render(f"OOP | FPS: {int(fps)} | N: {len(particles)}", True, (255,0,0))
        screen.blit(text, (10,10))
        pygame.display.flip()
        clock.tick(120)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    run()
