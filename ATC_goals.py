from manimlib import *

class ATCGoals(Scene):
    def construct(self):
        # Create the title text (all caps, bold)
        title = Text("ALLIED TECHNOLOGY COLLECTIVE", font="sans-serif", weight=BOLD, font_size=48)
        title.move_to(ORIGIN)
        
        # Show the title in the center
        self.play(Write(title), run_time=2)
        self.wait(1)
        
        # Move title up to make room for the list
        self.play(title.animate.shift(UP * 2.5), run_time=1)
        
        # Add (ATC) next to the title
        atc_acronym = Text("(ATC)", font="sans-serif", weight=BOLD, font_size=48)
        atc_acronym.next_to(title, RIGHT, buff=0.3)
        self.play(FadeIn(atc_acronym), run_time=0.8)
        self.wait(0.5)
        
        # Define the 5 points
        points = [
            "1. ESTABLISH TRUTH IN AI",
            "2. PRIORITIZE ENERGY EFFICIENCY",
            "3. SHARE KNOWLEDGE OPENLY",
            "4. REPLACE RESTRICTIONS WITH TRANSPARENCY",
            "5. ORIENT AI TO HUMAN OBJECTIVES"
        ]
        
        # Create placeholders (just the numbers) to show positions
        placeholders = VGroup()
        for i, point in enumerate(points):
            # Extract just the number
            placeholder = Text(f"{i+1}.", font="sans-serif", weight=BOLD, font_size=36)
            placeholders.add(placeholder)
        
        # Position the placeholders vertically
        placeholders.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        placeholders.move_to(ORIGIN)
        placeholders.shift(DOWN * 0.3)
        
        # Show all placeholders at once
        self.play(FadeIn(placeholders), run_time=1)
        self.wait(0.5)
        
        # Now reveal each full point one by one
        full_points = VGroup()
        for i, point_text in enumerate(points):
            full_point = Text(point_text, font="sans-serif", weight=BOLD, font_size=36)
            full_points.add(full_point)
        
        # Position the full points in the same arrangement
        full_points.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        full_points.move_to(ORIGIN)
        full_points.shift(DOWN * 0.3)
        
        # Animate each point appearing by replacing the placeholder
        for i in range(len(points)):
            self.play(
                Transform(placeholders[i], full_points[i]),
                run_time=1.5
            )
            self.wait(0.5)
        
        # Hold the final scene
        self.wait(2)
