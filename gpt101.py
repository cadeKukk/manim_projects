from manimlib import *
import numpy as np

class BasicNodeInteraction(Scene):
    def get_node_color(self, weight):
        """Convert weight (0-1) to color gradient with exaggerated differences"""
        # Apply power transformation to exaggerate differences
        # Square the weight to make differences more pronounced
        enhanced_weight = weight ** 2
        # Use black to white for maximum contrast
        return interpolate_color(BLACK, WHITE, enhanced_weight)
    
    def construct(self):
        # Create two nodes as circles with transparent grey
        node1 = Circle(radius=0.8, color=GREY, fill_opacity=0.8, stroke_width=0)
        node1.move_to(LEFT * 3)
        
        node2 = Circle(radius=0.8, color=GREY, fill_opacity=0.8, stroke_width=0) 
        node2.move_to(RIGHT * 3)
        
        # Initial weights for the nodes
        weight1 = 0.3
        weight2 = 0.7
        
        # Update node colors based on initial weights
        node1.set_color(self.get_node_color(weight1))
        node2.set_color(self.get_node_color(weight2))
        
        # Add weight labels next to the nodes
        label1 = Text(f"{weight1:.1f}", font="Arial", color=WHITE)
        label1.move_to(node1.get_center() + DOWN * 1.2)
        
        label2 = Text(f"{weight2:.1f}", font="Arial", color=WHITE)
        label2.move_to(node2.get_center() + DOWN * 1.2)
        
        # Create simple line connection between nodes
        connection = Line(node1.get_center(), node2.get_center(), color=GREY)
        
        # Title
        title = Text("NODE WEIGHTS & CONNECTION", font="Arial", color=WHITE)
        title.move_to(UP * 3.5)
        
        # Show title first
        self.play(ShowCreation(title))
        self.wait(1)
        
        # Show the nodes with their weights
        self.play(
            ShowCreation(node1),
            ShowCreation(node2)
        )
        
        # Show the weight labels
        self.play(
            ShowCreation(label1),
            ShowCreation(label2)
        )
        self.wait(1)
        
        # Show simple line connection
        self.play(ShowCreation(connection))
        self.wait(1)
        
        # Show weight update notification
        update_text = Text("PROCESSING SIGNAL", font="Arial", color=YELLOW)
        update_text.move_to(UP * 2.5)
        
        self.play(ShowCreation(update_text))
        self.wait(1)
        
        # Update weights: node2 receives input from node1
        new_weight2 = min(1.0, weight2 + weight1 * 0.5)  # Simplified weight update
        new_label2 = Text(f"{new_weight2:.1f}", font="Arial", color=WHITE)
        new_label2.move_to(node2.get_center() + DOWN * 1.2)
        
        # Update display text
        new_update_text = Text(f"WEIGHT UPDATED: {new_weight2:.1f}", font="Arial", color=GREEN)
        new_update_text.move_to(UP * 2.5)
        
        # Node 2 reacts - update color based on new weight and scale
        self.play(
            node2.animate.set_color(self.get_node_color(new_weight2)),
            Transform(label2, new_label2),
            Transform(update_text, new_update_text),
            node2.animate.scale(1.2),
            run_time=1
        )
        
        self.play(
            node2.animate.scale(1/1.2),
            run_time=0.5
        )
        
        self.wait(1)
        
        # Show connection strengthening based on successful transmission
        connection_strong = Line(
            node1.get_center(), 
            node2.get_center(), 
            color=ORANGE,
            stroke_width=8
        )
        
        connection_text = Text("CONNECTION STRENGTH: HIGH", font="Arial", color=ORANGE)
        connection_text.move_to(DOWN * 3)
        
        self.play(
            Transform(connection, connection_strong),
            ShowCreation(connection_text)
        )
        
        self.wait(1)
        
        # Final demonstration - show multiple weight updates
        for i in range(3):
            # Update weight (small increments)
            weight1 += 0.1
            new_weight2 = min(1.0, new_weight2 + 0.05)
            
            new_label2 = Text(f"{new_weight2:.1f}", font="Arial", color=WHITE)
            new_label2.move_to(node2.get_center() + DOWN * 1.2)
            
            # Quick update with color change based on new weight
            self.play(
                Transform(label2, new_label2),
                node2.animate.set_color(self.get_node_color(new_weight2)),
                node2.animate.scale(1.1),
                run_time=0.8
            )
            
            self.play(
                node2.animate.scale(1/1.1),
                run_time=0.4
            )
            
            self.wait(0.5)
        
        # Show final weights
        final_text = Text(f"FINAL WEIGHTS: {weight1:.1f} → {new_weight2:.1f}", font="Arial", color=WHITE)
        final_text.move_to(DOWN * 2)
        
        self.play(ShowCreation(final_text))
        self.wait(2)
