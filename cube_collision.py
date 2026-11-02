from manimlib import *
import numpy as np


class CubeCollision(Scene):
    def construct(self):
        self.camera.background_color = "#080818"

        # --- Helper: build an isometric-looking cube from 3 polygons ---
        def make_cube(cx, cy, size, base_color):
            depth = size * 0.30
            angle = PI / 5
            dx = depth * np.cos(angle)
            dy = depth * np.sin(angle)

            bl = np.array([cx - size / 2, cy - size / 2, 0])
            br = np.array([cx + size / 2, cy - size / 2, 0])
            tr = np.array([cx + size / 2, cy + size / 2, 0])
            tl = np.array([cx - size / 2, cy + size / 2, 0])
            offset = np.array([dx, dy, 0])

            front = Polygon(bl, br, tr, tl)
            front.set_fill(base_color, opacity=1)
            front.set_stroke(interpolate_color(base_color, WHITE, 0.4), width=1.5)

            top = Polygon(tl, tr, tr + offset, tl + offset)
            top.set_fill(interpolate_color(base_color, WHITE, 0.35), opacity=1)
            top.set_stroke(interpolate_color(base_color, WHITE, 0.4), width=1)

            side = Polygon(br, tr, tr + offset, br + offset)
            side.set_fill(interpolate_color(base_color, BLACK, 0.40), opacity=1)
            side.set_stroke(interpolate_color(base_color, WHITE, 0.4), width=1)

            return VGroup(front, top, side)

        # --- Scene geometry ---
        floor_y = -2.8
        floor = Line(LEFT * 8, RIGHT * 8, color="#2a3a55", stroke_width=3)
        floor.move_to([0, floor_y, 0])

        # Subtle tick marks along floor
        ticks = VGroup(*[
            Line([x, floor_y, 0], [x, floor_y - 0.12, 0],
                 color="#1a2a3a", stroke_width=1)
            for x in np.arange(-7, 8, 0.8)
        ])

        # --- Cube parameters ---
        small_size = 0.75
        big_size   = 2.0

        small_y = floor_y + small_size / 2
        big_y   = floor_y + big_size   / 2

        small_start_x = -5.8
        big_start_x   =  1.8

        # Elastic collision physics  (mass proportional to area)
        m1 = 1.0
        m2 = (big_size / small_size) ** 2          # ≈ 7.1
        v0 = 5.0                                   # small cube initial speed

        v1_after = (m1 - m2) / (m1 + m2) * v0    # bounces back  (negative)
        v2_after =  2 * m1  / (m1 + m2) * v0     # creeps forward (small)

        # --- Build objects ---
        small_cube = make_cube(small_start_x, small_y, small_size, "#2277ff")
        big_cube   = make_cube(big_start_x,   big_y,   big_size,   "#ff4411")

        # Soft glow halos under each cube
        def make_halo(cx, cy, w, color):
            h = Ellipse(width=w * 1.3, height=0.18)
            h.set_fill(color, opacity=0.22)
            h.set_stroke(opacity=0)
            h.move_to([cx, floor_y + 0.04, 0])
            return h

        small_halo = make_halo(small_start_x, floor_y, small_size, "#2277ff")
        big_halo   = make_halo(big_start_x,   floor_y, big_size,   "#ff4411")

        self.add(floor, ticks, big_halo, big_cube, small_halo, small_cube)

        # Keep halos tracking their cubes
        small_halo.add_updater(
            lambda m: m.move_to([small_cube.get_center()[0], floor_y + 0.04, 0])
        )
        big_halo.add_updater(
            lambda m: m.move_to([big_cube.get_center()[0],   floor_y + 0.04, 0])
        )

        # --- Phase 1: approach ---
        collision_x = big_start_x - big_size / 2 - small_size / 2
        approach_dist = collision_x - small_start_x

        self.play(
            small_cube.animate.shift(RIGHT * approach_dist),
            run_time=1.6,
            rate_func=linear,
        )

        # --- Impact flash ---
        impact = np.array([big_start_x - big_size / 2, (small_y + big_y) / 2, 0])
        self.play(
            Flash(impact, color=WHITE, flash_radius=0.9,
                  num_lines=18, line_length=0.45),
            run_time=0.18,
        )

        # Brief freeze so the hit registers visually
        self.wait(0.08)

        # --- Phase 2: recoil ---
        time_scale = 0.38
        small_shift = v1_after * 2.4 * time_scale   # goes left (negative)
        big_shift   = v2_after * 2.4 * time_scale   # goes right (small positive)

        self.play(
            small_cube.animate.shift(RIGHT * small_shift),
            big_cube.animate.shift(RIGHT * big_shift),
            run_time=2.4,
            rate_func=linear,
        )

        self.wait(1.5)
