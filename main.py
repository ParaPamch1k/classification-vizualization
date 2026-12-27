import numpy as np
import pygame as pg


class Point:
    def __init__(self, x: float, y: float, color):
        self.x = x
        self.y = y
        self.color = color


class PointsList:
    def __init__(self):
        self.points: list[Point] = []
        self.revision = 0

    def add(self, x: float, y: float, color):
        self.points.append(Point(x, y, color))
        self.revision += 1

    def clear(self):
        self.points.clear()
        self.revision += 1

    def as_arrays(self):
        if not self.points:
            return np.empty((0, 2), dtype=float), np.empty((0,), dtype=object)
        coords = np.array([[p.x, p.y] for p in self.points], dtype=float)
        colors = np.array([p.color for p in self.points], dtype=object)
        return coords, colors


class Canvas:
    def __init__(self, rect: pg.Rect, points_list: PointsList, invert_y: bool = True):
        self.rect = rect
        self.points_list = points_list
        self.invert_y = invert_y

    def screen_to_norm(self, px: int, py: int) -> tuple[float, float]:
        x = (px - self.rect.left) / self.rect.width
        y = (py - self.rect.top) / self.rect.height
        x = max(0.0, min(1.0, x))
        y = max(0.0, min(1.0, y))
        if self.invert_y:
            y = 1.0 - y
        return x, y

    def norm_to_screen(self, x: float, y: float) -> tuple[int, int]:
        if self.invert_y:
            y = 1.0 - y
        px = self.rect.left + x * self.rect.width
        py = self.rect.top + y * self.rect.height
        return int(round(px)), int(round(py))

    def handle_event(self, event: pg.event.Event, active_color) -> bool:
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                x, y = self.screen_to_norm(*event.pos)
                self.points_list.add(x, y, active_color)
                return True
        return False

    def draw(self, surface: pg.Surface):
        pg.draw.rect(surface, (20, 20, 24), self.rect)
        pg.draw.rect(surface, (80, 80, 95), self.rect, width=1)
        for p in self.points_list.points:
            px, py = self.norm_to_screen(p.x, p.y)
            pg.draw.circle(surface, p.color, (px, py), 5)


if __name__ == "__main__":
    pg.init()
    screen = pg.display.set_mode((900, 600))
    pg.display.set_caption("Classification Visualization")
    clock = pg.time.Clock()

    points = PointsList()
    canvas = Canvas(pg.Rect(20, 20, 560, 560), points)
    palette = [(255, 80, 80), (80, 180, 255), (90, 230, 130)]
    active_color = palette[0]

    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_1:
                    active_color = palette[0]
                elif event.key == pg.K_2:
                    active_color = palette[1]
                elif event.key == pg.K_3:
                    active_color = palette[2]
                elif event.key == pg.K_c:
                    points.clear()
            canvas.handle_event(event, active_color)

        screen.fill((12, 12, 15))
        canvas.draw(screen)
        pg.display.flip()
        clock.tick(60)

    pg.quit()

