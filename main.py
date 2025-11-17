import time, pygame as pg

from game.board import Board
from game.ui import draw_hud

WIDTH = 900
HEIGHT = 500

def main():
    pg.init()
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Air Hockey")
    clock = pg.time.Clock()
    running = True
    score_left = 0
    score_right = 0
    match_time = 120
    start_ts = time.time()
    board = Board(WIDTH, HEIGHT)
    while running:
        dt = clock.tick(60) / 1000.0
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
        board.update(dt)
        screen.fill((18, 18, 22))
        board.draw(screen)
        draw_hud(screen, score_left, score_right, start_ts, match_time)
        pg.display.flip()
        if time.time() - start_ts > match_time:
            running = False

if __name__ == '__main__':
    main()