from manimlib import *
import numpy as np


class AICostByNation(Scene):
    def construct(self):
        # Title
        title = Text("AI ENERGY CONSUMPTION BY NATION", font="Arial", font_size=42, weight=BOLD)
        title.to_edge(UP, buff=0.4)
        subtitle = Text("Annual Energy Cost (TWh)", font="Arial", font_size=28, color=GREY_A)
        subtitle.next_to(title, DOWN, buff=0.3)
        
        # Data: Nations and their AI energy consumption (in TWh)
        # These are estimated values showing relative scale
        nations_data = {
            "USA": [15, 28, 45, 68, 95],
            "China": [12, 25, 42, 65, 88],
            "EU": [8, 15, 25, 38, 52],
            "UK": [3, 6, 10, 15, 22],
            "Japan": [4, 7, 11, 16, 23],
            "Canada": [2, 4, 7, 11, 16]
        }
        
        years = ["2020", "2021", "2022", "2023", "2024"]
        
        # Colors for each nation
        colors = {
            "USA": "#4285F4",      # Google Blue
            "China": "#DB4437",    # Red
            "EU": "#F4B400",       # Yellow/Gold
            "UK": "#0F9D58",       # Green
            "Japan": "#AB47BC",    # Purple
            "Canada": "#FF6B35"    # Orange
        }
        
        # Set up axes
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 100, 20],
            width=10,
            height=5.5,
            axis_config={"include_tip": False, "stroke_width": 2},
        )
        axes.shift(DOWN * 0.5)
        
        # Y-axis label
        y_label = Text("Energy (TWh)", font="Arial", font_size=24, weight=BOLD)
        y_label.rotate(90 * DEGREES)
        y_label.next_to(axes.y_axis, LEFT, buff=0.5)
        
        # X-axis labels (years)
        x_labels = VGroup()
        for i, year in enumerate(years):
            label = Text(year, font="Arial", font_size=22)
            label.move_to(axes.c2p(i + 0.5, 0))
            label.shift(DOWN * 0.4)
            x_labels.add(label)
        
        # Y-axis tick labels
        y_labels = VGroup()
        for i in range(0, 101, 20):
            label = Text(str(i), font="Arial", font_size=20)
            label.move_to(axes.c2p(0, i))
            label.shift(LEFT * 0.4)
            y_labels.add(label)
        
        # Animate title appearance
        self.play(
            FadeIn(title),
            FadeIn(subtitle),
            run_time=1.2
        )
        self.wait(0.5)
        
        # Draw axes and labels
        self.play(
            ShowCreation(axes),
            FadeIn(y_label),
            FadeIn(x_labels),
            FadeIn(y_labels),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Create and animate lines for each nation
        all_lines = VGroup()
        all_dots = VGroup()
        legend_items = VGroup()
        
        # Create legend
        legend_start_pos = axes.c2p(5.2, 90)
        
        for idx, (nation, data) in enumerate(nations_data.items()):
            color = colors[nation]
            
            # Create points for the line
            points = [axes.c2p(i + 0.5, value) for i, value in enumerate(data)]
            
            # Create the line using smooth curves
            line = VMobject()
            line.set_points_smoothly(points)
            line.set_stroke(color=color, width=4)
            
            # Create dots at each data point
            dots = VGroup()
            for point in points:
                dot = Dot(point, radius=0.08, color=color)
                dots.add(dot)
            
            all_lines.add(line)
            all_dots.add(dots)
            
            # Add to legend
            legend_y = legend_start_pos[1] - idx * 0.6
            legend_line = Line(
                start=legend_start_pos + DOWN * idx * 0.6 + LEFT * 0.3,
                end=legend_start_pos + DOWN * idx * 0.6 + RIGHT * 0.3
            )
            legend_line.set_stroke(color=color, width=4)
            
            legend_text = Text(nation, font="Arial", font_size=22, color=color, weight=BOLD)
            legend_text.next_to(legend_line, RIGHT, buff=0.2)
            
            legend_item = VGroup(legend_line, legend_text)
            legend_items.add(legend_item)
        
        # Animate lines appearing one by one
        for i, (line, dots) in enumerate(zip(all_lines, all_dots)):
            self.play(
                ShowCreation(line),
                run_time=1.5
            )
            self.play(
                *[GrowFromCenter(dot) for dot in dots],
                run_time=0.8
            )
            # Show legend item
            self.play(
                FadeIn(legend_items[i]),
                run_time=0.5
            )
            self.wait(0.3)
        
        # Add value labels at the end of each line
        final_values = VGroup()
        for nation, data in nations_data.items():
            value = data[-1]
            color = colors[nation]
            point = axes.c2p(4.5, value)
            
            value_label = Text(f"{value}", font="Arial", font_size=20, color=color, weight=BOLD)
            value_label.next_to(point, RIGHT, buff=0.2)
            final_values.add(value_label)
        
        self.play(
            *[FadeIn(label) for label in final_values],
            run_time=1
        )
        
        self.wait(2)
        
        # ===== TRANSFORMATION TO SPENDING DATA =====
        
        # New data: AI development spending in billions of USD
        spending_data = {
            "USA": [63, 111, 171, 261, 378],
            "China": [28, 48, 75, 115, 165],
            "EU": [15, 28, 42, 65, 92],
            "UK": [8, 14, 22, 34, 48],
            "Japan": [10, 18, 28, 42, 58],
            "Canada": [5, 9, 15, 23, 32]
        }
        
        # Fade out current value labels
        self.play(
            *[FadeOut(label) for label in final_values],
            run_time=0.8
        )
        
        # Update title and subtitle
        new_title = Text("AI DEVELOPMENT SPENDING BY NATION", font="Arial", font_size=42, weight=BOLD)
        new_title.to_edge(UP, buff=0.4)
        new_subtitle = Text("Annual Investment (Billions USD)", font="Arial", font_size=28, color=GREY_A)
        new_subtitle.next_to(new_title, DOWN, buff=0.3)
        
        self.play(
            Transform(title, new_title),
            Transform(subtitle, new_subtitle),
            run_time=1.5
        )
        
        # Create new axes with different y-range for spending
        new_axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 400, 80],
            width=10,
            height=5.5,
            axis_config={"include_tip": False, "stroke_width": 2},
        )
        new_axes.shift(DOWN * 0.5)
        
        # New Y-axis label
        new_y_label = Text("Spending ($B)", font="Arial", font_size=24, weight=BOLD)
        new_y_label.rotate(90 * DEGREES)
        new_y_label.next_to(new_axes.y_axis, LEFT, buff=0.5)
        
        # New Y-axis tick labels
        new_y_labels = VGroup()
        for i in range(0, 401, 80):
            label = Text(str(i), font="Arial", font_size=20)
            label.move_to(new_axes.c2p(0, i))
            label.shift(LEFT * 0.4)
            new_y_labels.add(label)
        
        # Transform axes and labels
        self.play(
            Transform(axes, new_axes),
            Transform(y_label, new_y_label),
            Transform(y_labels, new_y_labels),
            run_time=1.5
        )
        
        # Create new lines and dots for spending data
        new_all_lines = VGroup()
        new_all_dots = VGroup()
        
        for idx, (nation, data) in enumerate(spending_data.items()):
            color = colors[nation]
            
            # Create points for the new line
            points = [new_axes.c2p(i + 0.5, value) for i, value in enumerate(data)]
            
            # Create the line using smooth curves
            new_line = VMobject()
            new_line.set_points_smoothly(points)
            new_line.set_stroke(color=color, width=4)
            
            # Create dots at each data point
            new_dots = VGroup()
            for point in points:
                dot = Dot(point, radius=0.08, color=color)
                new_dots.add(dot)
            
            new_all_lines.add(new_line)
            new_all_dots.add(new_dots)
        
        # Transform lines and dots simultaneously
        transforms = []
        for i in range(len(all_lines)):
            transforms.append(Transform(all_lines[i], new_all_lines[i]))
            transforms.append(Transform(all_dots[i], new_all_dots[i]))
        
        self.play(*transforms, run_time=2.5)
        self.wait(1)
        
        # Add new value labels for spending data
        new_final_values = VGroup()
        for nation, data in spending_data.items():
            value = data[-1]
            color = colors[nation]
            point = new_axes.c2p(4.5, value)
            
            value_label = Text(f"${value}B", font="Arial", font_size=20, color=color, weight=BOLD)
            value_label.next_to(point, RIGHT, buff=0.2)
            new_final_values.add(value_label)
        
        self.play(
            *[FadeIn(label) for label in new_final_values],
            run_time=1
        )
        
        self.wait(3)





