from manimlib import *
import numpy as np

class TwinPrimesHarmonicSeries(Scene):
    def construct(self):
        # Helper functions
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        def get_twin_primes(limit):
            twin_pairs = []
            for n in range(2, limit - 1):
                if is_prime(n) and is_prime(n + 2):
                    twin_pairs.append((n, n + 2))
            return twin_pairs
        
        def harmonic_term(n):
            return 1.0 / n
        
        # Configuration
        max_n = 50
        
        # Generate twin primes
        twin_primes = get_twin_primes(max_n)
        twin_prime_numbers = set()
        for p1, p2 in twin_primes:
            twin_prime_numbers.add(p1)
            twin_prime_numbers.add(p2)
        
        # Title
        title = Text("HARMONIC SERIES & TWIN PRIMES", font="Arial", font_size=48)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)
        
        # Create axes
        axes = Axes(
            x_range=[0, max_n + 5, 5],
            y_range=[0, 1.2, 0.2],
            width=12,
            height=6,
            axis_config={"color": WHITE},
        )
        axes.shift(DOWN * 0.5)
        
        # Axis labels
        x_label = Text("N", font="Arial", font_size=24)
        x_label.next_to(axes.x_axis.get_end(), RIGHT)
        y_label = Text("1/N", font="Arial", font_size=24)
        y_label.next_to(axes.y_axis.get_end(), UP)
        
        self.play(ShowCreation(axes))
        self.play(Write(x_label), Write(y_label))
        self.wait(1)
        
        # Create harmonic series bars
        bars = VGroup()
        bar_labels = VGroup()
        
        for n in range(1, max_n + 1):
            # Bar height in the axes' own units, so 1/N lines up with the y-axis
            height = axes.c2p(0, harmonic_term(n))[1] - axes.c2p(0, 0)[1]
            bar = Rectangle(
                height=height,
                width=0.15,
                fill_opacity=0.7,
                stroke_width=1,
                stroke_color=WHITE
            )
            
            # Position bar
            x_pos = axes.c2p(n, 0)[0]
            bar.move_to([x_pos, axes.c2p(0, 0)[1] + height/2, 0])
            
            # Color coding
            if n in twin_prime_numbers:
                bar.set_fill(RED)
            else:
                bar.set_fill(BLUE)
            
            bars.add(bar)
            
            # Add number labels for twin primes
            if n in twin_prime_numbers:
                label = Text(str(n), font="Arial", font_size=16)
                label.next_to(bar, DOWN, buff=0.1)
                bar_labels.add(label)
        
        # Animate the creation of bars
        caption = Text("BUILDING HARMONIC SERIES...", font="Arial", font_size=24).next_to(title, DOWN)
        self.play(Write(caption))
        
        for i, bar in enumerate(bars):
            if i + 1 in twin_prime_numbers:
                self.play(ShowCreation(bar), run_time=0.3)
            else:
                self.play(ShowCreation(bar), run_time=0.1)
        
        self.wait(1)
        
        # Highlight twin primes
        twin_prime_text = Text("TWIN PRIMES HIGHLIGHTED IN RED", font="Arial", font_size=24)
        twin_prime_text.next_to(title, DOWN)
        self.play(Transform(caption, twin_prime_text))
        
        # Add twin prime labels
        self.play(ShowCreation(bar_labels))
        self.wait(2)
        
        # Show twin prime pairs with arrows
        arrows = VGroup()
        pair_labels = VGroup()
        
        for i, (p1, p2) in enumerate(twin_primes[:6]):  # Show first 6 pairs
            # Find corresponding bars
            bar1 = bars[p1 - 1]
            bar2 = bars[p2 - 1]
            
            # Create curved arrow between twin primes
            start_point = bar1.get_top() + UP * 0.2
            end_point = bar2.get_top() + UP * 0.2
            
            # Calculate midpoint for curve
            mid_x = (start_point[0] + end_point[0]) / 2
            mid_y = max(start_point[1], end_point[1]) + 0.3
            mid_point = np.array([mid_x, mid_y, 0])
            
            arrow = CurvedArrow(start_point, end_point, angle=TAU/6, color=YELLOW)
            arrows.add(arrow)
            
            # Pair label
            pair_text = Text(f"({p1},{p2})", font="Arial", font_size=14)
            pair_text.move_to(mid_point + UP * 0.1)
            pair_labels.add(pair_text)
        
        # Animate twin prime connections
        connection_text = Text("TWIN PRIME PAIRS (DIFFER BY 2)", font="Arial", font_size=24)
        connection_text.next_to(title, DOWN)
        self.play(Transform(caption, connection_text))
        
        for arrow, label in zip(arrows, pair_labels):
            self.play(ShowCreation(arrow), Write(label), run_time=0.8)
        
        self.wait(2)
        
        # Show harmonic series sum visualization
        sum_text = Text("HARMONIC SERIES: 1 + 1/2 + 1/3 + 1/4 + ...", font="Arial", font_size=20)
        sum_text.next_to(title, DOWN)
        self.play(Transform(caption, sum_text))
        
        # Create running sum indicator
        running_sum = 0
        sum_value = DecimalNumber(0, num_decimal_places=3, font_size=24)
        sum_value.to_corner(UR).shift(DOWN * 0.9)
        sum_label = Text("PARTIAL SUM: ", font="Arial", font_size=24)
        sum_label.next_to(sum_value, LEFT)
        
        self.play(Write(sum_label), Write(sum_value))
        
        # Animate accumulation
        for n in range(1, min(21, max_n + 1)):
            running_sum += harmonic_term(n)
            bars[n-1].set_fill(GREEN, opacity=0.9)
            self.play(
                bars[n-1].animate.set_fill(GREEN, opacity=0.9),
                ChangeDecimalToValue(sum_value, running_sum),
                run_time=0.4
            )
        
        self.wait(2)
        
        # Final summary
        final_text = Text("TWIN PRIMES WITHIN THE HARMONIC SERIES", font="Arial", font_size=28)
        final_text.next_to(title, DOWN)
        self.play(Transform(caption, final_text))
        
        self.wait(3)
