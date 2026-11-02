from manimlib import *
import numpy as np

class NeuralNetworkForwardPass(Scene):
    
    def construct(self):
        
        # Zoom out the camera frame by 35% to accommodate text boxes and see everything clearly
        self.camera.frame.scale(1.60)
        
        # Network configuration - reduced input layer to match actual tokens
        layer_sizes = [12, 45, 45, 20]  # Input: 12 (actual tokens), Hidden1: 45, Hidden2: 45, Output: 20
        self.layer_colors = [BLUE, GREEN, YELLOW, RED]
        layer_names = ["INPUT", "HIDDEN 1", "HIDDEN 2", "OUTPUT"]
        
        # Network layout parameters
        layer_spacing = 3.5
        node_radius = 0.08
        max_nodes_per_column = 15
        
        # Create network structure
        layers = []
        connections = []
        
        # Create layers
        for i, (size, color) in enumerate(zip(layer_sizes, self.layer_colors)):
            layer = VGroup()
            x_pos = -5.25 + i * layer_spacing
            
            # Calculate node positions for this layer
            if size <= max_nodes_per_column:
                # Single column
                start_y = (size - 1) * 0.4 / 2
                for j in range(size):
                    y_pos = start_y - j * 0.4
                    # Create white nodes with initial low opacity
                    node = Circle(radius=node_radius, color=WHITE, fill_opacity=0.2, stroke_width=1, stroke_color=WHITE)
                    node.move_to(np.array([x_pos, y_pos, 0]))
                    layer.add(node)
            else:
                # Multiple columns
                nodes_per_column = max_nodes_per_column
                num_columns = int(np.ceil(size / nodes_per_column))
                
                for col in range(num_columns):
                    nodes_in_this_col = min(nodes_per_column, size - col * nodes_per_column)
                    start_y = (nodes_in_this_col - 1) * 0.4 / 2
                    col_x = x_pos + (col - (num_columns - 1) / 2) * 0.3
                    
                    for j in range(nodes_in_this_col):
                        y_pos = start_y - j * 0.4
                        # Create white nodes with initial low opacity
                        node = Circle(radius=node_radius, color=WHITE, fill_opacity=0.2, stroke_width=1, stroke_color=WHITE)
                        node.move_to(np.array([col_x, y_pos, 0]))
                        layer.add(node)
            
            layers.append(layer)
        
        # Create connections between layers
        for i in range(len(layers) - 1):
            layer_connections = VGroup()
            current_layer = layers[i]
            next_layer = layers[i + 1]
            
            # Variable connection density based on layer pair
            if i == 0:  # Input to Hidden Layer 1 - more connections
                connection_density = 0.7  # Show 70% of connections
            elif i == 2:  # Hidden Layer 2 to Output - more connections
                connection_density = 0.65  # Show 65% of connections
            else:  # Hidden Layer 1 to Hidden Layer 2 - standard density
                connection_density = 0.3  # Show 30% of connections
            
            for current_node in current_layer:
                for next_node in next_layer:
                    if np.random.random() < connection_density:
                        connection = Line(
                            current_node.get_center(),
                            next_node.get_center(),
                            stroke_width=0.5,
                            stroke_opacity=0.3,
                            color=WHITE  # Make connections white too
                        )
                        layer_connections.add(connection)
            
            connections.append(layer_connections)
        
        # Create layer labels
        labels = VGroup()
        for i, (layer, name, color) in enumerate(zip(layers, layer_names, self.layer_colors)):
            x_pos = -5.25 + i * layer_spacing
            label = Text(name, font="Arial", color=color)
            label.scale(0.6)
            label.move_to(np.array([x_pos, -4, 0]))
            labels.add(label)
        
        # Create input and output text boxes
        input_box = Rectangle(width=3, height=2, color=WHITE, stroke_width=2)
        input_box.move_to(np.array([-8.5, 0, 0]))
        input_box_label = Text("INPUT", font="Arial", color=WHITE)
        input_box_label.scale(0.7)
        input_box_label.move_to(np.array([-8.5, 1.3, 0]))
        
        output_box = Rectangle(width=3, height=2, color=WHITE, stroke_width=2)
        output_box.move_to(np.array([8.5, 0, 0]))
        output_box_label = Text("OUTPUT", font="Arial", color=WHITE)
        output_box_label.scale(0.7)
        output_box_label.move_to(np.array([8.5, 1.3, 0]))
        
        # Create title
        title = Text("NEURAL NETWORK FORWARD PASS", font="Arial", color=WHITE)
        title.scale(1.2)
        title.move_to(np.array([0, 4.5, 0]))
        
        # Animation sequence
        self.play(ShowCreation(title))
        self.wait(0.5)
        
        # Show text boxes
        self.play(
            ShowCreation(input_box),
            ShowCreation(input_box_label),
            ShowCreation(output_box),
            ShowCreation(output_box_label)
        )
        self.wait(0.5)
        
        # Show network structure
        self.play(ShowCreation(labels))
        self.wait(0.5)
        
        # Show layers one by one
        for i, layer in enumerate(layers):
            self.play(ShowCreation(layer), run_time=0.8)
            self.wait(0.3)
        
        # Show connections
        for connection_group in connections:
            self.play(ShowCreation(connection_group), run_time=0.5)
        
        self.wait(1)
        
        # Show input prompt and tokenization (DETAILED - first pass)
        self.show_input_processing(layers[0], input_box, detailed=True)
        
        # Forward pass animation (PRE-TRAINING)
        self.show_forward_pass(layers, connections, "PRE-TRAINING")
        
        # Show output (PRE-TRAINING - poor accuracy)
        output_text_obj = self.show_output(output_box, layers[-1], is_second_pass=False)
        
        # Clear output box text before backward pass - fade out existing PARIS text
        self.play(FadeOut(output_text_obj), run_time=0.5)
        
        self.wait(1)
        
        # Backward pass animation
        self.show_backward_pass(layers, connections)
        
        self.wait(1)
        
        # Reset nodes from previous backward pass state before second forward pass
        layer_reset_animations = []
        
        for i, layer in enumerate(layers):
            original_layer = layer.copy()
            for node in original_layer:
                node.set_fill(WHITE, opacity=0.2)
                node.set_stroke(WHITE, width=1)
            layer_reset_animations.append(
                Transform(layer, original_layer)
            )
        
        # Reset nodes to base state before second forward pass
        self.play(*layer_reset_animations, run_time=1.0)
        self.wait(0.5)
        
        # Show input processing again for the second forward pass (SIMPLIFIED)
        self.show_input_processing(layers[0], input_box, detailed=False)
        
        # Forward pass animation (POST-TRAINING)
        self.show_forward_pass(layers, connections, "POST-TRAINING")
        
        # Show improved output and update stats
        self.show_improved_output(output_box, layers[-1])
        
        self.wait(2)
    
    def show_input_processing(self, input_layer, input_box, detailed=True):
        # Create and type the input prompt - split into two lines for better centering
        line1 = "WHAT IS THE CAPITAL"
        line2 = "OF FRANCE?"
        
        # Create two text objects for the two lines - LARGER BUT NOT BOLD
        input_text_line1 = Text("", font="Arial", color=GREEN)
        input_text_line1.scale(0.5)  # Keep increased size for better visibility
        input_text_line1.move_to(input_box.get_center() + np.array([0, 0.3, 0]))
        
        input_text_line2 = Text("", font="Arial", color=GREEN)
        input_text_line2.scale(0.5)  # Keep increased size for better visibility
        input_text_line2.move_to(input_box.get_center() + np.array([0, -0.3, 0]))
        
        self.play(ShowCreation(input_text_line1), ShowCreation(input_text_line2))
        
        # Type out the first line character by character - LARGER BUT NOT BOLD
        for i in range(len(line1)):
            new_text = Text(line1[:i+1], font="Arial", color=GREEN)
            new_text.scale(0.5)  # Keep increased size for better visibility
            new_text.move_to(input_box.get_center() + np.array([0, 0.3, 0]))
            self.play(Transform(input_text_line1, new_text), run_time=0.1)
        
        # Type out the second line character by character - LARGER BUT NOT BOLD
        for i in range(len(line2)):
            new_text = Text(line2[:i+1], font="Arial", color=GREEN)
            new_text.scale(0.5)  # Keep increased size for better visibility
            new_text.move_to(input_box.get_center() + np.array([0, -0.3, 0]))
            self.play(Transform(input_text_line2, new_text), run_time=0.1)
        
        self.wait(1)
        
        if detailed:
            # DETAILED TOKENIZATION ANIMATION (first pass)
            # Enhanced tokenization visualization - BIGGER ARROWS AND TOKENS
            tokenize_text = Text("TOKENIZING", font="Arial", color=YELLOW)
            tokenize_text.scale(0.6)  # Back to normal size
            tokenize_text.move_to(np.array([-8.5, -1.5, 0]))  # Back to original position
            
            self.play(ShowCreation(tokenize_text))
            self.wait(0.5)
            
            # Create individual word objects for precise highlighting - NORMAL TEXT SIZE
            words = ["WHAT", "IS", "THE", "CAPITAL", "OF", "FRANCE?"]
            word_objects = []
            
            # Position words horizontally - normal spacing
            total_width = 0
            word_widths = []
            
            # Calculate word widths first - NORMAL TEXT SIZE
            for word in words:
                word_obj = Text(word, font="Arial", color=WHITE)
                word_obj.scale(0.4)  # Back to normal size
                word_widths.append(word_obj.get_width())
                total_width += word_obj.get_width()
            
            # Add normal spacing between words
            spacing = 0.2  # Back to normal spacing
            total_width += spacing * (len(words) - 1)
            
            # Position words
            start_x = -8.5 - total_width / 2
            current_x = start_x
            
            for i, word in enumerate(words):
                word_obj = Text(word, font="Arial", color=WHITE)
                word_obj.scale(0.4)  # Back to normal size
                word_obj.move_to(np.array([current_x + word_widths[i]/2, -2.2, 0]))  # Back to original position
                word_objects.append(word_obj)
                current_x += word_widths[i] + spacing
            
            # Show all words
            self.play(*[ShowCreation(word_obj) for word_obj in word_objects])
            self.wait(0.5)
            
            # Define token mapping to word segments
            token_mappings = [
                ("<BOS>", None, None),  # Special token
                ("WH", 0, "WH"),       # WHAT -> WH
                ("AT", 0, "AT"),       # WHAT -> AT  
                ("IS", 1, "IS"),       # IS -> IS
                ("THE", 2, "THE"),     # THE -> THE
                ("CAP", 3, "CAP"),     # CAPITAL -> CAP
                ("ITAL", 3, "ITAL"),   # CAPITAL -> ITAL
                ("OF", 4, "OF"),       # OF -> OF
                ("FR", 5, "FR"),       # FRANCE? -> FR
                ("ANCE", 5, "ANCE"),   # FRANCE? -> ANCE
                ("?", 5, "?"),         # FRANCE? -> ?
                ("<EOS>", None, None)  # Special token
            ]
            
            # Zoom in to focus on the tokenization process
            self.play(self.camera.frame.animate.scale(0.7).move_to(np.array([-7, -2.5, 0])), run_time=1.5)
            self.wait(0.3)
            
            # Create breakdown title - NORMAL SIZE
            breakdown_title = Text("TEXT BREAKDOWN:", font="Arial", color=WHITE)
            breakdown_title.scale(0.5)  # Back to normal size
            breakdown_title.move_to(np.array([-8.5, -2.8, 0]))  # Back to original position
            
            self.play(ShowCreation(breakdown_title))
            self.wait(0.3)
            
            # Show step-by-step tokenization with precise highlighting - BIGGER TOKENS AND ARROWS
            token_objects = []
            
            for i, (token, word_idx, segment) in enumerate(token_mappings):
                # Position for this token - MORE SPACING FOR BIGGER TOKENS
                col = i % 6
                row = i // 6
                x_pos = -10 + col * 0.8  # Keep wider spacing for bigger tokens
                y_pos = -3.2 - row * 0.6  # Keep taller spacing for bigger tokens
                
                # Create the token - BIGGER
                token_obj = Text(token, font="Arial", color=ORANGE)
                token_obj.scale(0.35)  # Keep tokens bigger
                token_obj.move_to(np.array([x_pos, y_pos, 0]))
                
                # Handle highlighting for real word segments
                if word_idx is not None and segment and segment in words[word_idx]:
                    word_obj = word_objects[word_idx]
                    
                    # Create highlight box around the specific segment in the word - BETTER POSITIONING
                    if segment == words[word_idx]:
                        # Highlight entire word
                        highlight_box = Rectangle(
                            width=word_obj.get_width() + 0.15,  # Keep bigger padding
                            height=word_obj.get_height() + 0.15,
                            color=YELLOW,
                            fill_opacity=0.4,  # Keep more opaque
                            stroke_width=3  # Keep thicker stroke
                        )
                        highlight_box.move_to(word_obj.get_center())
                    else:
                        # Highlight part of word - MORE ACCURATE POSITIONING
                        word_text = words[word_idx]
                        segment_start = word_text.find(segment)
                        
                        if segment_start != -1:
                            # Create text objects to measure exact positions
                            before_segment = word_text[:segment_start]
                            segment_only = segment
                            
                            # Measure the width of text before the segment
                            if before_segment:
                                before_text = Text(before_segment, font="Arial", color=WHITE)
                                before_text.scale(0.4)
                                before_width = before_text.get_width()
                            else:
                                before_width = 0
                            
                            # Measure the width of the segment itself
                            segment_text = Text(segment_only, font="Arial", color=WHITE)
                            segment_text.scale(0.4)
                            segment_width = segment_text.get_width()
                            
                            # Calculate accurate position
                            word_left = word_obj.get_left()[0]
                            segment_center_x = word_left + before_width + segment_width / 2
                            
                            highlight_box = Rectangle(
                                width=segment_width + 0.1,  # Keep bigger padding
                                height=word_obj.get_height() + 0.1,
                                color=YELLOW,
                                fill_opacity=0.4,  # Keep more opaque
                                stroke_width=3  # Keep thicker stroke
                            )
                            highlight_box.move_to(np.array([segment_center_x, word_obj.get_center()[1], 0]))
                        else:
                            # Fallback - highlight whole word
                            highlight_box = Rectangle(
                                width=word_obj.get_width() + 0.15,
                                height=word_obj.get_height() + 0.15,
                                color=YELLOW,
                                fill_opacity=0.4,
                                stroke_width=3
                            )
                            highlight_box.move_to(word_obj.get_center())
                    
                    # Show the breakdown process - SLOWER FOR BETTER VISIBILITY
                    self.play(ShowCreation(highlight_box), run_time=0.5)  # Keep slower
                    
                    # Create an arrow from highlighted segment to token - BIGGER ARROW
                    arrow = Arrow(
                        highlight_box.get_bottom(),
                        token_obj.get_top(),
                        color=YELLOW,
                        stroke_width=3,  # Keep thicker arrow
                        max_tip_length_to_length_ratio=0.2  # Keep bigger arrow tip
                    )
                    
                    self.play(ShowCreation(arrow), run_time=0.4)  # Keep slower
                    self.play(ShowCreation(token_obj), run_time=0.4)  # Keep slower
                    
                    # Clean up the arrow and highlight for next iteration
                    self.play(FadeOut(arrow), FadeOut(highlight_box), run_time=0.3)
                    
                else:
                    # For special tokens like <BOS> and <EOS>
                    self.play(ShowCreation(token_obj), run_time=0.4)  # Keep slower
                
                token_objects.append(token_obj)
                self.wait(0.15)  # Keep longer wait
            
            # Clean up the demonstration text
            self.play(FadeOut(breakdown_title), *[FadeOut(word_obj) for word_obj in word_objects], run_time=0.5)
            
            # Show final organized token grid - NORMAL SIZE
            final_tokens_title = Text("FINAL TOKENS:", font="Arial", color=BLUE)
            final_tokens_title.scale(0.5)  # Back to normal size
            final_tokens_title.move_to(np.array([-8.5, -2.8, 0]))  # Back to original position
            
            self.play(ShowCreation(final_tokens_title))
            self.wait(0.8)  # Keep longer wait
            
            # NEW STEP: Show numeric embeddings
            self.wait(0.5)
            
            # Clear previous title and show embeddings title
            embeddings_title = Text("CONVERTING TO NUMERIC EMBEDDINGS:", font="Arial", color=TEAL)
            embeddings_title.scale(0.5)
            embeddings_title.move_to(np.array([-8.5, -2.8, 0]))
            
            self.play(Transform(final_tokens_title, embeddings_title))
            self.wait(0.5)
            
            # Define 4-digit numeric embeddings for each token
            embedding_data = [
                ("<BOS>", "1247"),
                ("WH", "6723"),
                ("AT", "3481"),
                ("IS", "2389"),
                ("THE", "7834"),
                ("CAP", "4567"),
                ("ITAL", "3478"),
                ("OF", "8912"),
                ("FR", "2378"),
                ("ANCE", "4567"),
                ("?", "1289"),
                ("<EOS>", "7845")
            ]
            
            # Show embedding conversion process
            embedding_objects = []
            
            for i, (token, embedding) in enumerate(embedding_data):
                # Get the corresponding token object and position embedding directly below it
                token_obj = token_objects[i]
                token_center = token_obj.get_center()
                
                # Position embedding directly under the token
                embedding_pos = np.array([token_center[0], token_center[1] - 0.4, 0])
                
                # Create embedding number display
                embedding_text = Text(embedding, font="Arial", color=TEAL)
                embedding_text.scale(0.35)  # Slightly larger for better visibility
                embedding_text.move_to(embedding_pos)
                
                # Show transformation from token to embedding with arrow
                arrow = Arrow(
                    token_obj.get_bottom(),
                    embedding_text.get_top(),
                    color=TEAL,
                    stroke_width=2,
                    max_tip_length_to_length_ratio=0.15
                )
                
                # Animate the transformation
                self.play(
                    ShowCreation(arrow),
                    run_time=0.3
                )
                self.play(
                    ShowCreation(embedding_text),
                    run_time=0.4
                )
                
                # Clean up arrow
                self.play(FadeOut(arrow), run_time=0.2)
                
                embedding_objects.append(embedding_text)
                self.wait(0.1)
            
            self.wait(0.8)
            
            # Show explanation of embeddings
            explanation_text = Text("EACH TOKEN → 4-DIGIT NUMERIC ID", font="Arial", color=WHITE)
            explanation_text.scale(0.4)
            explanation_text.move_to(np.array([-8.5, -4.5, 0]))
            
            self.play(ShowCreation(explanation_text))
            self.wait(1.0)
            
            # Zoom out before moving embeddings to input nodes
            self.play(self.camera.frame.animate.scale(1/0.7).move_to(np.array([0, 0, 0])), run_time=1.5)
            self.wait(0.5)
            
            # Animate embeddings moving to input nodes
            input_nodes = list(input_layer)[:12]
            
            embedding_to_node_animations = []
            for embedding_obj, node in zip(embedding_objects, input_nodes):
                embedding_copy = embedding_obj.copy()
                embedding_copy.set_color(BLUE)
                embedding_copy.scale(0.8)  # Appropriate scale for 4-digit numbers in nodes
                
                embedding_to_node_animations.append(
                    AnimationGroup(
                        Transform(embedding_obj, embedding_copy.move_to(node.get_center())),
                        node.animate.set_fill(WHITE, opacity=0.8),
                        run_time=0.8  # Keep slower animation
                    )
                )
            
            # Play embedding-to-node animations in batches
            batch_size = 4  # Keep smaller batches for better visibility
            for i in range(0, len(embedding_to_node_animations), batch_size):
                batch = embedding_to_node_animations[i:i+batch_size]
                self.play(*batch)
            
            # Clean up tokenization text and remaining objects
            cleanup_objects = [tokenize_text, input_text_line1, input_text_line2, final_tokens_title, explanation_text] + token_objects + embedding_objects
            self.play(*[FadeOut(obj) for obj in cleanup_objects], run_time=0.5)
            
        else:
            # SIMPLIFIED TOKENIZATION ANIMATION (second pass)
            # Quick tokenization text
            tokenize_text = Text("TOKENIZING INPUT...", font="Arial", color=YELLOW)
            tokenize_text.scale(0.6)
            tokenize_text.move_to(np.array([-8.5, -1.5, 0]))
            
            self.play(ShowCreation(tokenize_text))
            self.wait(0.5)
            
            # Create simple token display
            tokens = ["<BOS>", "WH", "AT", "IS", "THE", "CAP", "ITAL", "OF", "FR", "ANCE", "?", "<EOS>"]
            token_objects = []
            
            for i, token in enumerate(tokens):
                col = i % 6
                row = i // 6
                x_pos = -9.5 + col * 0.6
                y_pos = -2.2 - row * 0.4
                
                token_obj = Text(token, font="Arial", color=ORANGE)
                token_obj.scale(0.25)
                token_obj.move_to(np.array([x_pos, y_pos, 0]))
                token_objects.append(token_obj)
            
            # Show all tokens quickly
            self.play(*[ShowCreation(token_obj) for token_obj in token_objects], run_time=1.0)
            self.wait(0.5)
            
            # Quick token-to-node animation
            input_nodes = list(input_layer)[:12]
            
            token_to_node_animations = []
            for token_obj, node in zip(token_objects, input_nodes):
                token_copy = token_obj.copy()
                token_copy.set_color(BLUE)
                token_copy.scale(0.3)
                
                token_to_node_animations.append(
                    AnimationGroup(
                        Transform(token_obj, token_copy.move_to(node.get_center())),
                        node.animate.set_fill(WHITE, opacity=0.8),
                        run_time=0.4
                    )
                )
            
            # Play all animations at once for speed
            self.play(*token_to_node_animations)
            
            # Clean up quickly
            cleanup_objects = [tokenize_text, input_text_line1, input_text_line2] + token_objects
            self.play(*[FadeOut(obj) for obj in cleanup_objects], run_time=0.3)
        
        self.wait(0.5)
    
    def show_output(self, output_box, output_layer, is_second_pass=False):
        # Removed output processing text indicator to clean up display
        
        # Step 1: Show output layer activation with different probabilities
        # Simulate different activation levels in output nodes
        output_nodes = list(output_layer)
        if is_second_pass:
            # After training - much better accuracy
            activations = [0.95, 0.88, 0.92, 0.78, 0.85, 0.45, 0.32, 0.28, 0.15, 0.22,
                           0.18, 0.35, 0.12, 0.08, 0.25, 0.19, 0.42, 0.38, 0.29, 0.14]
        else:
            # Before training - more realistic distributed uncertainty
            activations = [0.28, 0.25, 0.19, 0.16, 0.12, 0.31, 0.27, 0.23, 0.20, 0.18,
                           0.22, 0.26, 0.24, 0.21, 0.17, 0.15, 0.13, 0.11, 0.09, 0.07]
        
        # Animate output nodes with different activation levels
        activation_animations = []
        for i, (node, activation) in enumerate(zip(output_nodes, activations)):
            # Create a copy with brightness based on activation
            activated_node = node.copy()
            activated_node.set_fill(WHITE, opacity=activation)
            activated_node.set_stroke(WHITE, width=1)
            
            activation_animations.append(
                Transform(node, activated_node)
            )
        
        self.play(*activation_animations, run_time=2.0)
        self.wait(1)
        
        # Step 2: Show probability distribution conversion
        # Show top probability tokens - moved up to avoid overlap
        vocab_tokens = ["PARIS", "LONDON", "ROME", "BERLIN", "MADRID"]
        
        if is_second_pass:
            # After training - much better accuracy
            probabilities = ["94.2%", "2.1%", "1.8%", "1.2%", "0.7%"]
            confidence_value = "94.2%"
            model_accuracy = "98.7%"
        else:
            # Before training - more realistic distributed uncertainty
            probabilities = ["28.3%", "24.7%", "18.9%", "16.2%", "11.9%"]
            confidence_value = "28.3%"
            model_accuracy = "34.6%"
        
        prob_display = VGroup()
        for i, (token, prob) in enumerate(zip(vocab_tokens, probabilities)):
            token_text = Text(f"{token}: {prob}", font="Arial", color=WHITE)
            if i == 0:  # Highlight the top choice
                if is_second_pass:
                    token_text.set_color(GREEN)  # Confident green after training
                else:
                    token_text.set_color(YELLOW)  # Uncertain yellow before training
                token_text.scale(0.5)
            elif i <= 2 and not is_second_pass:  # Highlight top 3 choices in first pass to show uncertainty
                token_text.set_color(ORANGE)  # Show multiple viable options
                token_text.scale(0.45)
            else:
                token_text.scale(0.4)
            
            token_text.move_to(np.array([8.5, 0.8 - i * 0.25, 0]))  # Moved up from 0.5 and tighter spacing
            prob_display.add(token_text)
        
        self.play(ShowCreation(prob_display), run_time=2.0)
        self.wait(1.5)
        
        # Step 3: Show token selection process
        # Highlight the selected token with animation
        paris_token = prob_display[0]
        if is_second_pass:
            highlight_box = Rectangle(width=2.0, height=0.4, color=GREEN, stroke_width=3)
        else:
            highlight_box = Rectangle(width=2.0, height=0.4, color=YELLOW, stroke_width=3)
        highlight_box.move_to(paris_token.get_center())
        
        self.play(ShowCreation(highlight_box))
        if is_second_pass:
            self.play(
                paris_token.animate.scale(1.2).set_color(GREEN),
                run_time=1.0
            )
        else:
            self.play(
                paris_token.animate.scale(1.2).set_color(YELLOW),
                run_time=1.0
            )
        self.wait(1)
        
        # Step 4: Show final output generation
        # Clean up probability display
        self.play(
            FadeOut(prob_display),
            FadeOut(highlight_box),
            run_time=0.5
        )
        
        # Show the final output with typing effect - LARGER BUT NOT BOLD
        output_text = Text("", font="Arial", color=GREEN)
        output_text.scale(1.0)  # Keep increased size for better visibility
        output_text.move_to(output_box.get_center())
        self.play(ShowCreation(output_text))
        
        # Type out "PARIS" letter by letter - LARGER BUT NOT BOLD
        final_word = "PARIS"
        for i in range(len(final_word)):
            new_text = Text(final_word[:i+1], font="Arial", color=GREEN)
            new_text.scale(1.0)  # Keep increased size for better visibility
            new_text.move_to(output_box.get_center())
            self.play(Transform(output_text, new_text), run_time=0.3)
        
        self.wait(1)
        
        # Show confidence and accuracy metrics - positioned to avoid overlap
        confidence_text = Text(f"CONFIDENCE: {confidence_value}", font="Arial", color=BLUE)
        confidence_text.scale(0.5)
        confidence_text.move_to(np.array([8.5, -1.2, 0]))

        accuracy_text = Text(f"MODEL ACCURACY: {model_accuracy}", font="Arial", color=TEAL)
        accuracy_text.scale(0.5)
        accuracy_text.move_to(np.array([8.5, -1.6, 0]))

        processing_time = Text("PROCESSING TIME: 0.23s", font="Arial", color=PINK)
        processing_time.scale(0.5)
        processing_time.move_to(np.array([8.5, -2.0, 0]))
        
        self.play(
            ShowCreation(confidence_text),
            ShowCreation(accuracy_text),
            ShowCreation(processing_time)
        )
        self.wait(2)
        
        # Stats remain visible (no processing text to clean up)
        
        self.wait(1)
        
        # Store stats for potential updates
        self.confidence_text = confidence_text
        self.accuracy_text = accuracy_text
        self.processing_time = processing_time
        return output_text
    
    def show_improved_output(self, output_box, output_layer):
        # Removed output processing text indicator to clean up display
        
        # Show improved output layer activation
        output_nodes = list(output_layer)
        activations = [0.95, 0.88, 0.92, 0.78, 0.85, 0.45, 0.32, 0.28, 0.15, 0.22,
                       0.18, 0.35, 0.12, 0.08, 0.25, 0.19, 0.42, 0.38, 0.29, 0.14]
        
        # Animate output nodes with improved activation levels
        activation_animations = []
        for i, (node, activation) in enumerate(zip(output_nodes, activations)):
            activated_node = node.copy()
            activated_node.set_fill(WHITE, opacity=activation)
            activated_node.set_stroke(WHITE, width=1)
                
            activation_animations.append(Transform(node, activated_node))
        
        self.play(*activation_animations, run_time=2.0)
        self.wait(1)
        
        # Show improved probability distribution - more realistic and distributed
        vocab_tokens = ["PARIS", "LONDON", "ROME", "BERLIN", "MADRID"]
        probabilities = ["82.4%", "8.1%", "4.2%", "3.1%", "2.2%"]
        
        prob_display = VGroup()
        for i, (token, prob) in enumerate(zip(vocab_tokens, probabilities)):
            token_text = Text(f"{token}: {prob}", font="Arial", color=WHITE)
            if i == 0:  # Highlight the top choice
                token_text.set_color(GREEN)  # Confident green after training
                token_text.scale(0.5)
            else:
                token_text.scale(0.4)
            
            token_text.move_to(np.array([8.5, 0.8 - i * 0.25, 0]))
            prob_display.add(token_text)
        
        self.play(ShowCreation(prob_display), run_time=2.0)
        self.wait(1.5)
        
        # Show token selection process
        paris_token = prob_display[0]
        highlight_box = Rectangle(width=2.0, height=0.4, color=GREEN, stroke_width=3)
        highlight_box.move_to(paris_token.get_center())
        
        self.play(ShowCreation(highlight_box))
        self.play(
            paris_token.animate.scale(1.2).set_color(GREEN),
            run_time=1.0
        )
        self.wait(1)
        
        # Clean up probability display
        self.play(
            FadeOut(prob_display),
            FadeOut(highlight_box),
            run_time=0.5
        )
        
        # Type out improved "PARIS" in the output box - LARGER BUT NOT BOLD
        output_text = Text("", font="Arial", color=GREEN)
        output_text.scale(1.0)  # Keep increased size for better visibility
        output_text.move_to(output_box.get_center())
        self.play(ShowCreation(output_text))
        
        final_word = "PARIS"
        for i in range(len(final_word)):
            new_text = Text(final_word[:i+1], font="Arial", color=GREEN)
            new_text.scale(1.0)  # Keep increased size for better visibility
            new_text.move_to(output_box.get_center())
            self.play(Transform(output_text, new_text), run_time=0.3)
        
        self.wait(1)
        
        # Update the existing stats with improved values - SIMPLE HIGHLIGHT AND UPDATE
        new_confidence_text = Text("CONFIDENCE: 82.4%", font="Arial", color=BLUE)
        new_confidence_text.scale(0.5)
        new_confidence_text.move_to(np.array([8.5, -1.2, 0]))

        new_accuracy_text = Text("MODEL ACCURACY: 89.3%", font="Arial", color=TEAL)
        new_accuracy_text.scale(0.5)
        new_accuracy_text.move_to(np.array([8.5, -1.6, 0]))

        # Simple highlight effect - expand briefly then update immediately
        self.play(
            self.confidence_text.animate.scale(1.3).set_color(YELLOW),
            self.accuracy_text.animate.scale(1.3).set_color(YELLOW),
            run_time=0.3
        )
        
        # Update to new values immediately
        self.play(
            Transform(self.confidence_text, new_confidence_text),
            Transform(self.accuracy_text, new_accuracy_text),
            run_time=0.5
        )
        
        self.wait(1)
        
        # No processing indicator to clean up
        
        self.wait(1)
    
    def show_forward_pass(self, layers, connections, pass_type):
        # Add text indicator - moved up to avoid overlap with title
        forward_pass_text = Text(f"FORWARD PASS ({pass_type})", font="Arial", color=WHITE)
        forward_pass_text.scale(0.8)
        forward_pass_text.move_to(np.array([0, 3.2, 0]))  # Moved down from 3.5
        self.play(ShowCreation(forward_pass_text))
        
        # Create smooth wave propagation using succession of animations
        layer_delay = 0.4  # Delay between each layer activation
        
        # Create smooth progressive wave activation with individual connection chaos
        wave_animations = []
        
        # Create wave effect that flows from input to output
        for i, layer in enumerate(layers):
            # Layer activation with white nodes and weight-based opacity
            layer_highlight = layer.copy()
            for node in layer_highlight:
                # Random weight between 0.3 and 1.0 for visualization
                weight = 0.3 + np.random.random() * 0.7
                node.set_fill(WHITE, opacity=weight)
                node.set_stroke(WHITE, width=1)
            
            wave_animations.append(
                AnimationGroup(
                    Transform(layer, layer_highlight),
                    run_time=1.2
                )
            )
            
            # Individual connection activation (if not the last layer)
            if i < len(connections):
                connection_group = connections[i]
                
                # Create individual connection animations for chaotic effect
                for j, connection in enumerate(connection_group):
                    connection_highlight = connection.copy()
                    connection_highlight.set_stroke(width=2, opacity=0.8)
                    connection_highlight.set_color(YELLOW)
                    
                    # Add slight random timing variation for chaos
                    connection_duration = 0.3 + np.random.random() * 0.4  # 0.3 to 0.7 seconds
                    
                    wave_animations.append(
                        AnimationGroup(
                            Transform(connection, connection_highlight),
                            run_time=connection_duration
                        )
                    )
        
        # Play wave animations with smooth overlapping succession
        self.play(
            Succession(*wave_animations, lag_ratio=0.95),
            run_time=6.0
        )
        
        # Hold the activated state briefly and ensure all layers maintain their state
        self.wait(0.8)
        
        # Explicitly preserve activated node states for all layers
        for i, layer in enumerate(layers):
            for node in layer:
                # Generate consistent weight-based opacity for each node
                weight = 0.3 + np.random.random() * 0.7
                node.set_fill(WHITE, opacity=weight)
                node.set_stroke(WHITE, width=1)
        
        # Clean up text but keep nodes activated
        self.play(
            FadeOut(forward_pass_text),
            run_time=0.5
        )
        
        # Keep connections reset but leave nodes activated
        connection_reset_animations = []
        
        for i, connection_group in enumerate(connections):
            original_connections = connections[i].copy()
            original_connections.set_stroke(width=0.5, opacity=0.3)
            original_connections.set_color(WHITE)
            connection_reset_animations.append(
                Transform(connection_group, original_connections)
            )
        
        # Reset only connections to normal state
        self.play(
            *connection_reset_animations,
            run_time=1.5
        )
        
        self.wait(1)
    
    def show_backward_pass(self, layers, connections):
        # Reset nodes from previous forward pass state
        layer_reset_animations = []
        
        for i, layer in enumerate(layers):
            original_layer = layer.copy()
            for node in original_layer:
                node.set_fill(WHITE, opacity=0.2)
                node.set_stroke(WHITE, width=1)
            layer_reset_animations.append(
                Transform(layer, original_layer)
            )
        
        # Reset nodes to base state before backward pass
        self.play(*layer_reset_animations, run_time=1.0)
        self.wait(0.5)
        
        # Add text indicator - moved up to avoid overlap with title
        backward_pass_text = Text("BACKWARD PASS", font="Arial", color=WHITE)
        backward_pass_text.scale(0.8)
        backward_pass_text.move_to(np.array([0, 3.2, 0]))  # Moved down from 3.5
        self.play(ShowCreation(backward_pass_text))
        
        # Create smooth progressive wave activation in reverse (output to input)
        wave_animations = []
        
        # Create wave effect that flows from output to input (reverse direction)
        for i in reversed(range(len(layers))):
            layer = layers[i]
            # Layer activation with white nodes and weight-based opacity
            layer_highlight = layer.copy()
            for node in layer_highlight:
                # Random weight between 0.3 and 1.0 for visualization
                weight = 0.3 + np.random.random() * 0.7
                node.set_fill(WHITE, opacity=weight)
                node.set_stroke(WHITE, width=1)
            
            wave_animations.append(
                AnimationGroup(
                    Transform(layer, layer_highlight),
                    run_time=1.2
                )
            )
            
            # Connection activation (if not the first layer)
            if i > 0:  # i-1 because we're going backwards
                connection_highlight = connections[i-1].copy()
                
                # Create individual connection animations for chaotic effect
                for j, connection in enumerate(connections[i-1]):
                    connection_highlight_single = connection.copy()
                    connection_highlight_single.set_stroke(width=2, opacity=0.8)
                    connection_highlight_single.set_color(ORANGE)
                    
                    # Add slight random timing variation for chaos
                    connection_duration = 0.3 + np.random.random() * 0.4  # 0.3 to 0.7 seconds
                    
                    wave_animations.append(
                        AnimationGroup(
                            Transform(connection, connection_highlight_single),
                            run_time=connection_duration
                        )
                    )
        
        # Play wave animations with smooth overlapping succession
        self.play(
            Succession(*wave_animations, lag_ratio=0.95),
            run_time=6.0
        )
        
        self.wait(0.8)
        
        # Explicitly preserve activated node states for all layers
        for i, layer in enumerate(layers):
            for node in layer:
                # Generate consistent weight-based opacity for each node
                weight = 0.3 + np.random.random() * 0.7
                node.set_fill(WHITE, opacity=weight)
                node.set_stroke(WHITE, width=1)
        
        # Clean up text but keep nodes activated
        self.play(
            FadeOut(backward_pass_text),
            run_time=0.5
        )
        
        # Keep connections reset but leave nodes activated  
        connection_reset_animations = []
        
        for i, connection_group in enumerate(connections):
            original_connections = connections[i].copy()
            original_connections.set_stroke(width=0.5, opacity=0.3)
            original_connections.set_color(WHITE)
            connection_reset_animations.append(
                Transform(connection_group, original_connections)
            )
        
        # Reset only connections to normal state
        self.play(
            *connection_reset_animations,
            run_time=1.5
        )
        
        self.wait(1)
        
        # Clean up text
        self.play(
            FadeOut(backward_pass_text),
            run_time=0.5
        )

# Alternative scene with different visualization
class NeuralNetworkPulse(Scene):
    def construct(self):
        # Network configuration
        layer_sizes = [25, 30, 30, 15]  # ~100 nodes total
        layer_colors = [BLUE, GREEN, YELLOW, RED]
        
        # Create network
        layers = []
        layer_spacing = 3.0
        
        for i, (size, color) in enumerate(zip(layer_sizes, layer_colors)):
            layer = VGroup()
            x_pos = -4.5 + i * layer_spacing
            
            # Create nodes in a more compact grid
            if size <= 20:
                # Single column
                start_y = (size - 1) * 0.3 / 2
                for j in range(size):
                    y_pos = start_y - j * 0.3
                    node = Circle(radius=0.06, color=color, fill_opacity=0.7, stroke_width=0)
                    node.move_to(np.array([x_pos, y_pos, 0]))
                    layer.add(node)
            else:
                # Grid layout
                cols = int(np.ceil(np.sqrt(size)))
                rows = int(np.ceil(size / cols))
                
                node_idx = 0
                for row in range(rows):
                    for col in range(cols):
                        if node_idx >= size:
                            break
                        
                        x_offset = (col - (cols - 1) / 2) * 0.25
                        y_offset = (row - (rows - 1) / 2) * 0.25
                        
                        node = Circle(radius=0.06, color=color, fill_opacity=0.7, stroke_width=0)
                        node.move_to(np.array([x_pos + x_offset, y_offset, 0]))
                        layer.add(node)
                        node_idx += 1
            
            layers.append(layer)
        
        # Show network
        title = Text("NEURAL NETWORK PULSE ANIMATION", font="Arial", color=WHITE, weight=BOLD)
        title.move_to(np.array([0, 3.5, 0]))
        
        self.play(ShowCreation(title))
        
        for layer in layers:
            self.play(ShowCreation(layer), run_time=0.6)
        
        self.wait(1)
        
        # Pulse animation
        for _ in range(3):  # Repeat 3 times
            for i, layer in enumerate(layers):
                # Create pulse effect
                pulse = layer.copy()
                pulse.set_fill(opacity=1.0)
                pulse.scale(1.3)
                
                self.play(
                    Transform(layer, pulse),
                    run_time=0.3
                )
                
                # Reset
                reset = layers[i].copy()
                self.play(
                    Transform(layer, reset),
                    run_time=0.3
                )
                
                self.wait(0.1)
        
        self.wait(2)
