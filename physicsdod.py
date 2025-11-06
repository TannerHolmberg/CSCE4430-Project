import pygame
import numpy as np
import sys

# Simulation constants
DT = 0.016
K = 0.8
C = 0.02
NONLIN = 0.15
WIDTH, HEIGHT = 800, 600

def run():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Data-Oriented Particles (NumPy)")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24)

    # start empty
    x = np.empty(0, dtype=np.float32)
    y = np.empty(0, dtype=np.float32)
    vx = np.empty(0, dtype=np.float32)
    vy = np.empty(0, dtype=np.float32)
    colors = np.empty((0,3), dtype=np.uint8)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        fps = clock.get_fps()

        # keep adding until fps ~60
        if fps >= 60 or len(x) == 0:
            n_new = 100
            rng = np.random.default_rng()
            x = np.concatenate([x, rng.uniform(0, WIDTH, n_new).astype(np.float32)])
            y = np.concatenate([y, rng.uniform(0, HEIGHT, n_new).astype(np.float32)])
            vx = np.concatenate([vx, rng.uniform(-1, 1, n_new).astype(np.float32)])
            vy = np.concatenate([vy, rng.uniform(-1, 1, n_new).astype(np.float32)])
            colors = np.concatenate([colors, rng.integers(50, 255, size=(n_new,3), dtype=np.uint8)])

        # Vectorized update
        ax = -(K * (x - WIDTH*0.5)) - C*vx + NONLIN*np.sin(y*0.01, dtype=np.float32)
        ay = -(K * (y - HEIGHT*0.5)) - C*vy + NONLIN*np.cos(x*0.01, dtype=np.float32)
        vx += ax*DT
        vy += ay*DT
        x  += vx*DT
        y  += vy*DT
        x %= WIDTH
        y %= HEIGHT

        # Draw
        screen.fill((0,0,0))
        for i in range(len(x)):
            pygame.draw.circle(screen, colors[i], (int(x[i]), int(y[i])), 2)

        text = font.render(f"DOD NumPy | FPS: {int(fps)} | N: {len(x)}", True, (255,0,0))
        screen.blit(text, (10,10))
        pygame.display.flip()
        clock.tick(120)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    run()
