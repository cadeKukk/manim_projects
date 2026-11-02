from manimlib import *

class TokenizationDemo(Scene):
    def construct(self):
        # Title
        title = Text("AI TOKENIZATION", font="Arial", font_size=60)
        title.to_edge(UP)
        self.play(ShowCreation(title))
        self.wait(1)
        
        # Original text
        input_text = Text("HELLO WORLD!", font="Arial", font_size=48)
        input_text.move_to(UP * 2)
        self.play(ShowCreation(input_text))
        self.wait(1)
        
        # Step 1: Split into tokens
        step1_label = Text("STEP 1: SPLIT INTO TOKENS", font="Arial", font_size=36)
        step1_label.move_to(ORIGIN)
        self.play(ShowCreation(step1_label))
        self.wait(1)
        self.play(FadeOut(step1_label))
        
        # Create individual token boxes
        tokens = ["HEL", "LO", " ", "WOR", "LD", "!"]
        token_objects = []
        token_boxes = []
        
        # Calculate starting position
        total_width = len(tokens) * 1.5
        start_x = -total_width / 2 + 0.75
        
        for i, token in enumerate(tokens):
            # Create token text
            token_text = Text(token, font="Arial", font_size=32)
            token_text.move_to(UP * 0.5 + RIGHT * (start_x + i * 1.5))
            
            # Create box around token
            box = Rectangle(width=1.2, height=0.8)
            box.move_to(token_text.get_center())
            box.set_stroke(color=BLUE, width=3)
            
            token_objects.append(token_text)
            token_boxes.append(box)
        
        # Animate splitting
        self.play(
            FadeOut(input_text),
            *[ShowCreation(box) for box in token_boxes],
            *[ShowCreation(text) for text in token_objects]
        )
        self.wait(1)
        
        # Step 2: Convert to token IDs
        step2_label = Text("STEP 2: CONVERT TO TOKEN IDS", font="Arial", font_size=36)
        step2_label.move_to(DOWN * 1.5)
        self.play(ShowCreation(step2_label))
        self.wait(1)
        self.play(FadeOut(step2_label))
        
        # Create token ID objects
        token_ids = [1523, 4321, 0, 8765, 2341, 33]
        id_objects = []
        id_boxes = []
        arrows = []
        
        for i, token_id in enumerate(token_ids):
            # Create ID text
            id_text = Text(str(token_id), font="Arial", font_size=32)
            id_text.move_to(DOWN * 1.5 + RIGHT * (start_x + i * 1.5))
            
            # Create box around ID
            id_box = Rectangle(width=1.2, height=0.8)
            id_box.move_to(id_text.get_center())
            id_box.set_stroke(color=GREEN, width=3)
            
            # Create arrow from token to ID
            start_point = token_boxes[i].get_bottom()
            end_point = id_box.get_top()
            arrow = Arrow(start_point, end_point, buff=0.1)
            arrow.set_color(GREY)
            
            id_objects.append(id_text)
            id_boxes.append(id_box)
            arrows.append(arrow)
        
        # Animate conversion
        self.play(*[ShowCreation(arrow) for arrow in arrows])
        self.wait(0.5)
        self.play(
            *[ShowCreation(box) for box in id_boxes],
            *[ShowCreation(text) for text in id_objects]
        )
        self.wait(2)
        
        # Step 3: Show final result
        final_label = Text("TOKEN IDS READY FOR AI MODEL", font="Arial", font_size=36)
        final_label.move_to(DOWN * 3)
        self.play(ShowCreation(final_label))
        self.wait(2)
        
        # Highlight the token IDs
        self.play(
            *[id_box.animate.set_stroke(color=YELLOW, width=5) for id_box in id_boxes]
        )
        self.wait(1)
        
        # Fade out everything
        self.play(
            *[FadeOut(obj) for obj in token_objects + token_boxes + 
              id_objects + id_boxes + arrows + [title, final_label]]
        )
        self.wait(1)

