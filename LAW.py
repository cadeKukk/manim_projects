from manimlib import *

class LawHierarchy(Scene):
    def construct(self):
        # Create three concentric circles - aligned at the bottom edge
        # All circles will have their bottom edge at y = -3.7 (moved down 15%)
        bottom_align = -3.7
        
        outer_circle = Circle(radius=3.5, stroke_width=0)
        outer_circle.set_fill("#CD8357", opacity=1)  # Orange/copper color
        outer_circle.move_to(UP * (bottom_align + 3.5))  # Center at bottom + radius
        
        middle_circle = Circle(radius=2.5, stroke_width=0)
        middle_circle.set_fill("#4A7BA7", opacity=1)  # Blue color
        middle_circle.move_to(UP * (bottom_align + 2.5))  # Center at bottom + radius
        
        inner_circle = Circle(radius=1.7, stroke_width=0)
        inner_circle.set_fill("#5A7F5A", opacity=1)  # Green color
        inner_circle.move_to(UP * (bottom_align + 1.7))  # Center at bottom + radius
        
        # Create text labels - all bold and uppercase
        # Position labels inside their respective circles only
        eternal_text = Text("ETERNAL LAW", font_size=52, weight=BOLD, color=BLACK)
        eternal_text.move_to(UP * 2.0)  # In the orange ring only
        
        natural_text = Text("NATURAL LAW", font_size=52, weight=BOLD, color=BLACK)
        natural_text.move_to(UP * 0.0)  # In the blue ring only
        
        human_text = Text("HUMAN LAW", font_size=52, weight=BOLD, color=BLACK)
        human_text.move_to(DOWN * 2.0)
        
        # Add everything to the scene
        self.add(outer_circle)
        self.add(middle_circle)
        self.add(inner_circle)
        self.add(eternal_text)
        self.add(natural_text)
        self.add(human_text)
        
        # Wait a moment
        self.wait(2)
        
        # Animate natural law expanding to fill eternal law
        # Scale factor: 3.5/2.5 = 1.4
        # Position shift: move up by 1.0 to align with outer circle center
        # Push eternal law text out and fade it away
        self.play(
            middle_circle.animate.scale(1.4).shift(UP * 1.0),
            natural_text.animate.shift(UP * 1.0),
            eternal_text.animate.shift(UP * 2.0).set_opacity(0),
            run_time=3
        )
        
        # Wait a moment
        self.wait(2)
        
        # Animate natural law consuming human law
        # Fade out human law elements
        self.play(
            inner_circle.animate.set_opacity(0),
            human_text.animate.set_opacity(0),
            run_time=3
        )
        
        # Keep the final scene displayed
        self.wait(2)




