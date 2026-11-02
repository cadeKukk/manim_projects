from manimlib import *
import numpy as np


class AIBreakdown(Scene):
    def construct(self):
        # Final layer colors
        hardware_color = "#76B900"  # Nvidia green
        cuda_color = "#FF6B35"
        framework_color = "#4ECDC4"
        model_color = "#95E1D3"
        component_color = "#F38181"
        io_color = "#AA96DA"
        
        # Box dimensions
        box_height = 0.8
        box_width = 6
        
        # All layers start perfectly stacked at center (no gaps, seamless)
        # Shift up slightly to use full screen now that title is removed
        center_pos = UP * 0.5
        
        # LAYER 1: HARDWARE (Bottom)
        hardware_box = Rectangle(width=box_width, height=box_height)
        hardware_box.set_fill(BLUE, opacity=1)
        hardware_box.set_stroke(BLUE, width=0)  # No border initially
        hardware_box.move_to(center_pos + DOWN * box_height * 2)
        
        # LAYER 2: CUDA/Driver Layer
        cuda_box = Rectangle(width=box_width, height=box_height)
        cuda_box.set_fill(BLUE, opacity=1)
        cuda_box.set_stroke(BLUE, width=0)  # No border initially
        cuda_box.move_to(center_pos + DOWN * box_height * 1)
        
        # LAYER 3: Framework Layer
        framework_box = Rectangle(width=box_width, height=box_height)
        framework_box.set_fill(BLUE, opacity=1)
        framework_box.set_stroke(BLUE, width=0)  # No border initially
        framework_box.move_to(center_pos)
        
        # LAYER 4: Model Architecture
        model_box = Rectangle(width=box_width, height=box_height)
        model_box.set_fill(BLUE, opacity=1)
        model_box.set_stroke(BLUE, width=0)  # No border initially
        model_box.move_to(center_pos + UP * box_height * 1)
        
        # LAYER 5: Attention mechanism (starts full width)
        attention_box = Rectangle(width=box_width * 0.5, height=box_height)
        attention_box.set_fill(BLUE, opacity=1)
        attention_box.set_stroke(BLUE, width=0)  # No border initially
        attention_box.move_to(center_pos + UP * box_height * 2 + LEFT * box_width * 0.25)
        
        # Feed-forward network (starts full width)
        ffn_box = Rectangle(width=box_width * 0.5, height=box_height)
        ffn_box.set_fill(BLUE, opacity=1)
        ffn_box.set_stroke(BLUE, width=0)  # No border initially
        ffn_box.move_to(center_pos + UP * box_height * 2 + RIGHT * box_width * 0.25)
        
        # LAYER 6: Tokenizer (starts full width)
        tokenizer_box = Rectangle(width=box_width * 0.5, height=box_height)
        tokenizer_box.set_fill(BLUE, opacity=1)
        tokenizer_box.set_stroke(BLUE, width=0)  # No border initially
        tokenizer_box.move_to(center_pos + UP * box_height * 3 + LEFT * box_width * 0.25)
        
        # Embeddings (starts full width)
        embeddings_box = Rectangle(width=box_width * 0.5, height=box_height)
        embeddings_box.set_fill(BLUE, opacity=1)
        embeddings_box.set_stroke(BLUE, width=0)  # No border initially
        embeddings_box.move_to(center_pos + UP * box_height * 3 + RIGHT * box_width * 0.25)
        
        # Create labels (start invisible) - sized to fit inside boxes, ALL CAPS AND BOLD
        hardware_label = Text("NVIDIA GPU HARDWARE", font="Arial", font_size=24, color=WHITE, weight=BOLD)
        hardware_label.set_opacity(0)
        
        cuda_label = Text("CUDA / GPU DRIVERS", font="Arial", font_size=24, color=WHITE, weight=BOLD)
        cuda_label.set_opacity(0)
        
        framework_label = Text("PYTORCH / TENSORFLOW", font="Arial", font_size=24, color=WHITE, weight=BOLD)
        framework_label.set_opacity(0)
        
        model_label = Text("TRANSFORMER MODEL", font="Arial", font_size=24, color=WHITE, weight=BOLD)
        model_label.set_opacity(0)
        
        attention_label = Text("ATTENTION", font="Arial", font_size=22, color=WHITE, weight=BOLD)
        attention_label.set_opacity(0)
        
        ffn_label = Text("FEED-FORWARD", font="Arial", font_size=22, color=WHITE, weight=BOLD)
        ffn_label.set_opacity(0)
        
        tokenizer_label = Text("TOKENIZER", font="Arial", font_size=22, color=WHITE, weight=BOLD)
        tokenizer_label.set_opacity(0)
        
        embeddings_label = Text("EMBEDDINGS", font="Arial", font_size=22, color=WHITE, weight=BOLD)
        embeddings_label.set_opacity(0)
        
        # Show unified blue block with "AI" label (centered in the unified block)
        ai_label = Text("AI", font="Arial", font_size=100, color=WHITE, weight=BOLD)
        # Center the AI label in the middle of all stacked boxes
        ai_label.move_to(center_pos + UP * box_height * 0.5)
        
        all_boxes = VGroup(
            hardware_box, cuda_box, framework_box, model_box,
            attention_box, ffn_box, tokenizer_box, embeddings_box
        )
        
        # Start with boxes and label invisible
        all_boxes.set_opacity(0)
        ai_label.set_opacity(0)
        self.add(all_boxes, ai_label)
        
        # Fade in the unified AI block
        self.play(
            all_boxes.animate.set_opacity(1),
            ai_label.animate.set_opacity(1),
            run_time=1.5
        )
        self.wait(1)
        
        # Define final positions with vertical spacing
        final_spacing = 1.2
        
        # Fade out AI label immediately as split begins
        self.play(ai_label.animate.set_opacity(0), run_time=0.3)
        
        # Split animation: boxes move apart, change colors, and add borders simultaneously
        self.play(
            # Move and recolor boxes with borders - emphasize vertical separation
            hardware_box.animate.move_to(center_pos + DOWN * final_spacing * 3).set_fill(hardware_color, opacity=0.8).set_stroke(WHITE, width=2),
            cuda_box.animate.move_to(center_pos + DOWN * final_spacing * 2).set_fill(cuda_color, opacity=0.8).set_stroke(WHITE, width=2),
            framework_box.animate.move_to(center_pos + DOWN * final_spacing * 1).set_fill(framework_color, opacity=0.8).set_stroke(WHITE, width=2),
            model_box.animate.move_to(center_pos).set_fill(model_color, opacity=0.8).set_stroke(WHITE, width=2),
            attention_box.animate.move_to(center_pos + UP * final_spacing * 1 + LEFT * 1.6).set_fill(component_color, opacity=0.8).set_stroke(WHITE, width=2),
            ffn_box.animate.move_to(center_pos + UP * final_spacing * 1 + RIGHT * 1.6).set_fill(component_color, opacity=0.8).set_stroke(WHITE, width=2),
            tokenizer_box.animate.move_to(center_pos + UP * final_spacing * 2 + LEFT * 1.6).set_fill(io_color, opacity=0.8).set_stroke(WHITE, width=2),
            embeddings_box.animate.move_to(center_pos + UP * final_spacing * 2 + RIGHT * 1.6).set_fill(io_color, opacity=0.8).set_stroke(WHITE, width=2),
            run_time=2.5
        )
        self.wait(0.5)
        
        # Position labels inside the boxes
        hardware_label.move_to(hardware_box)
        cuda_label.move_to(cuda_box)
        framework_label.move_to(framework_box)
        model_label.move_to(model_box)
        attention_label.move_to(attention_box)
        ffn_label.move_to(ffn_box)
        tokenizer_label.move_to(tokenizer_box)
        embeddings_label.move_to(embeddings_box)
        
        # Fade in all labels
        self.play(
            hardware_label.animate.set_opacity(1),
            cuda_label.animate.set_opacity(1),
            framework_label.animate.set_opacity(1),
            model_label.animate.set_opacity(1),
            attention_label.animate.set_opacity(1),
            ffn_label.animate.set_opacity(1),
            tokenizer_label.animate.set_opacity(1),
            embeddings_label.animate.set_opacity(1),
            run_time=1.5
        )
        self.wait(1)
        
        # Highlight NVIDIA GPU Hardware box first
        hardware_highlight = Rectangle(
            width=hardware_box.get_width() + 0.2,
            height=hardware_box.get_height() + 0.2
        )
        hardware_highlight.move_to(hardware_box)
        hardware_highlight.set_stroke(YELLOW, width=4)
        hardware_highlight.set_fill(opacity=0)
        
        self.play(ShowCreation(hardware_highlight), run_time=1)
        self.wait(0.5)
        
        # Highlight the top 5 blocks (Tokenizer, Embeddings, Attention, FFN, Transformer Model)
        tokenizer_highlight = Rectangle(
            width=tokenizer_box.get_width() + 0.2,
            height=tokenizer_box.get_height() + 0.2
        )
        tokenizer_highlight.move_to(tokenizer_box)
        tokenizer_highlight.set_stroke(YELLOW, width=4)
        tokenizer_highlight.set_fill(opacity=0)
        
        embeddings_highlight = Rectangle(
            width=embeddings_box.get_width() + 0.2,
            height=embeddings_box.get_height() + 0.2
        )
        embeddings_highlight.move_to(embeddings_box)
        embeddings_highlight.set_stroke(YELLOW, width=4)
        embeddings_highlight.set_fill(opacity=0)
        
        attention_highlight = Rectangle(
            width=attention_box.get_width() + 0.2,
            height=attention_box.get_height() + 0.2
        )
        attention_highlight.move_to(attention_box)
        attention_highlight.set_stroke(YELLOW, width=4)
        attention_highlight.set_fill(opacity=0)
        
        ffn_highlight = Rectangle(
            width=ffn_box.get_width() + 0.2,
            height=ffn_box.get_height() + 0.2
        )
        ffn_highlight.move_to(ffn_box)
        ffn_highlight.set_stroke(YELLOW, width=4)
        ffn_highlight.set_fill(opacity=0)
        
        model_highlight = Rectangle(
            width=model_box.get_width() + 0.2,
            height=model_box.get_height() + 0.2
        )
        model_highlight.move_to(model_box)
        model_highlight.set_stroke(YELLOW, width=4)
        model_highlight.set_fill(opacity=0)
        
        # Draw all top 5 highlights simultaneously
        self.play(
            ShowCreation(tokenizer_highlight),
            ShowCreation(embeddings_highlight),
            ShowCreation(attention_highlight),
            ShowCreation(ffn_highlight),
            ShowCreation(model_highlight),
            run_time=1.5
        )
        
        # Hold the highlights until the end
        self.wait(3)


class DetailedDataFlow(Scene):
    """
    A more detailed visualization showing how data flows through each component
    """
    def construct(self):
        title = Text("DATA FLOW THROUGH AI SYSTEM", font="Arial", font_size=48)
        title.to_edge(UP)
        self.add(title)
        self.play(ShowCreation(title))
        self.wait()
        
        # Create a data packet that will flow through the system
        data_packet = Circle(radius=0.3)
        data_packet.set_fill(YELLOW, opacity=0.8)
        data_packet.set_stroke(WHITE, width=2)
        
        # Position labels
        stage_positions = [
            (DOWN * 3, "1. TEXT INPUT", BLUE),
            (DOWN * 2, "2. TOKENIZATION", "#AA96DA"),
            (DOWN * 1, "3. EMBEDDINGS", "#AA96DA"),
            (ORIGIN, "4. TRANSFORMER LAYERS", "#95E1D3"),
            (UP * 1, "5. ATTENTION MECHANISM", "#F38181"),
            (UP * 2, "6. GPU COMPUTATION", "#76B900"),
            (UP * 3, "7. OUTPUT GENERATION", RED)
        ]
        
        # Create stage markers
        for pos, label_text, color in stage_positions:
            marker = Circle(radius=0.2)
            marker.move_to(pos)
            marker.set_fill(color, opacity=0.6)
            marker.set_stroke(WHITE, width=2)
            
            label = Text(label_text, font="Arial", font_size=24)
            label.next_to(marker, RIGHT, buff=1)
            self.add(label)
            
            self.play(
                ShowCreation(marker),
                ShowCreation(label),
                run_time=0.5
            )
        
        # Animate data packet flowing through stages
        data_packet.move_to(DOWN * 3.5)
        self.play(ShowCreation(data_packet))
        
        for pos, _, _ in stage_positions:
            self.play(
                data_packet.animate.move_to(pos),
                data_packet.animate.rotate(PI/2),
                run_time=0.8
            )
            self.wait(0.3)
        
        # Show data multiplication at GPU level
        final_pos = data_packet.get_center()
        copies = VGroup(*[data_packet.copy() for _ in range(8)])
        
        self.play(
            *[copy.animate.shift(RIGHT * i * 0.5 + UP * (i % 2) * 0.5) 
              for i, copy in enumerate(copies)],
            run_time=1.5
        )
        
        parallel_text = Text("PARALLEL PROCESSING", font="Arial", font_size=32, color=YELLOW)
        parallel_text.shift(DOWN * 2)
        self.play(ShowCreation(parallel_text))
        
        self.wait(2)
