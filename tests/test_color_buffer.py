import random
import unittest

import numpy as np

from LiquidRed.camera import Camera
from LiquidRed.geometry import Point3d
from LiquidRed.grid import Renderer


def make_renderer(width=64, height=48):
    camera = Camera(position=(0, 0, 0))
    light = np.array([0.0, 0.0, -1.0])
    return Renderer(camera, light, width, height)


class TestColorBuffer(unittest.TestCase):
    def test_overlapping_triangles_keep_nearer_color(self):
        near_color = (220, 30, 40)
        far_color = (30, 140, 220)
        near_tri = (Point3d(-1, -1, 5), Point3d(1, -1, 5), Point3d(0, 1, 5))
        far_tri = (Point3d(-1, -1, 10), Point3d(1, -1, 10), Point3d(0, 1, 10))

        r = make_renderer(64, 48)
        cx, cy = 32, 24

        # Far first, then near
        r.draw_triangle(*far_tri, color=far_color)
        r.draw_triangle(*near_tri, color=near_color)
        np.testing.assert_array_equal(r.color[cy, cx], near_color)

        # Near first, then far: z-test must reject the farther triangle
        r.clear_grid()
        r.draw_triangle(*near_tri, color=near_color)
        r.draw_triangle(*far_tri, color=far_color)
        np.testing.assert_array_equal(r.color[cy, cx], near_color)

    def test_char_path_unchanged_without_color(self):
        r = make_renderer(64, 48)
        cx, cy = 32, 24

        r.draw_plane_xy(-1, 1, -1, 1, 8, char="X")
        self.assertEqual(r.grid[cy, cx], "X")
        np.testing.assert_array_equal(r.color[cy, cx], (0, 0, 0))

    def test_200_distinct_rgb_colors_without_palette(self):
        r = make_renderer(192, 108)
        r.clear_grid(background=(0, 0, 0))

        rng = random.Random(42)
        expected_colors = set()
        while len(expected_colors) < 200:
            color = (rng.randint(0, 255), rng.randint(0, 255), rng.randint(0, 255))
            if color != (0, 0, 0):
                expected_colors.add(color)

        for i, color in enumerate(expected_colors):
            col = i % 20
            row = i // 20
            x_world = (col - 10) * 0.25
            y_world = (row - 5) * 0.25
            r.draw_line(Point3d(x_world, y_world, 5), Point3d(x_world, y_world, 5), color=color)

        unique_colors = {tuple(int(c) for c in px) for px in r.color.reshape(-1, 3)} - {(0, 0, 0)}
        self.assertEqual(unique_colors, expected_colors)


if __name__ == "__main__":
    unittest.main()
