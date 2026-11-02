from manimlib import *
import numpy as np
import random

class SixLayerNeuralNetworkDemo(Scene):
    def construct(self):
        # Camera setup for better viewing
        self.camera.frame.scale(1.2)
        
        # 6-layer network architecture: Input -> Hidden1 -> Hidden2 -> Hidden3 -> Hidden4 -> Output
        self.layers = [8, 12, 16, 12, 8, 4]  # 6 layers with varying sizes
        
        # Vibrant color scheme for each layer
        self.layer_colors = [
            "#FF6B6B",  # Red - Input layer
            "#4ECDC4",  # Teal - Hidden layer 1
            "#45B7D1",  # Blue - Hidden layer 2
            "#96CEB4",  # Green - Hidden layer 3
            "#FFEAA7",  # Yellow - Hidden layer 4
            "#DDA0DD"   # Purple - Output layer
        ]
        
        # Create the complete neural network
        self.network, self.neurons, self.edges, self.all_edges = self.create_six_layer_network()
        
        # Add labels and titles
        self.add_network_labels()
        
        # Main animation sequence
        self.demonstrate_network_architecture()
        self.demonstrate_forward_propagation()
        # Comment out the rest for now to test the working forward propagation
        # self.demonstrate_detailed_connections()
        # self.demonstrate_activation_functions()
        # self.demonstrate_weight_matrices()
        # self.final_complete_activation()

    def create_six_layer_network(self):
        """Create a 6-layer neural network with full connectivity"""
        network = VGroup()
        neurons = []
        edges = VGroup()
        all_edges = []
        
        # Spacing configuration
        layer_spacing = 2.2
        base_neuron_spacing = 0.8
        
        # Create neurons for each layer
        for layer_idx, layer_size in enumerate(self.layers):
            layer = VGroup()
            
            # Adjust neuron spacing based on layer size
            neuron_spacing = base_neuron_spacing * (16 / max(layer_size, 8))
            
            for neuron_idx in range(layer_size):
                neuron = Circle(radius=0.08)
                neuron.set_fill(self.layer_colors[layer_idx], opacity=0.8)
                neuron.set_stroke(WHITE, width=1, opacity=0.6)
                
                # Position neurons
                x_pos = layer_spacing * layer_idx - (len(self.layers) - 1) * layer_spacing / 2
                y_pos = neuron_spacing * (neuron_idx - (layer_size - 1) / 2)
                
                neuron.move_to([x_pos, y_pos, 0])
                layer.add(neuron)
            
            neurons.append(layer)
            network.add(layer)
        
        # Create connections between all adjacent layers
        for layer_idx in range(len(self.layers) - 1):
            layer_connections = []
            
            for source_idx, source_neuron in enumerate(neurons[layer_idx]):
                neuron_connections = []
                
                for target_idx, target_neuron in enumerate(neurons[layer_idx + 1]):
                    # Create connection line
                    connection = Line(
                        source_neuron.get_center(),
                        target_neuron.get_center(),
                        stroke_width=0.5,
                        stroke_opacity=0.15,
                        color=GREY
                    )
                    edges.add(connection)
                    neuron_connections.append(connection)
                
                layer_connections.append(neuron_connections)
            all_edges.append(layer_connections)
        
        network.add(edges)
        return network, neurons, edges, all_edges

    def add_network_labels(self):
        """Add labels and titles to the network"""
        # Layer titles
        layer_titles = [
            "INPUT\nLAYER",
            "HIDDEN\nLAYER 1",
            "HIDDEN\nLAYER 2", 
            "HIDDEN\nLAYER 3",
            "HIDDEN\nLAYER 4",
            "OUTPUT\nLAYER"
        ]
        
        self.titles = VGroup()
        for idx, (layer, title) in enumerate(zip(self.neurons, layer_titles)):
            title_text = Text(title, font_size=16, weight=BOLD, color=self.layer_colors[idx])
            title_text.next_to(layer, UP, buff=0.3)
            self.titles.add(title_text)
        
        # Input/Output labels
        self.input_labels = VGroup()
        for i, neuron in enumerate(self.neurons[0]):
            label = Text(f"x{i+1}", font_size=12, color=WHITE)
            label.next_to(neuron, LEFT, buff=0.15)
            self.input_labels.add(label)
        
        self.output_labels = VGroup()
        for i, neuron in enumerate(self.neurons[-1]):
            label = Text(f"y{i+1}", font_size=12, color=WHITE)
            label.next_to(neuron, RIGHT, buff=0.15)
            self.output_labels.add(label)

    def demonstrate_network_architecture(self):
        """Show the basic network structure"""
        # Title
        main_title = Text("6-LAYER NEURAL NETWORK ARCHITECTURE", font_size=24, weight=BOLD)
        main_title.to_edge(UP, buff=0.5)
        
        self.play(Write(main_title), run_time=2)
        
        # Build network layer by layer
        self.play(ShowCreation(self.edges), run_time=3)
        
        for i, layer in enumerate(self.neurons):
            self.play(
                ShowCreation(layer),
                Write(self.titles[i]),
                run_time=1.5
            )
        
        # Add input/output labels
        self.play(
            Write(self.input_labels),
            Write(self.output_labels),
            run_time=2
        )
        
        self.wait(2)
        self.play(FadeOut(main_title))

    def demonstrate_forward_propagation(self):
        """Demonstrate smooth wave propagation with connection highlighting"""
        title = Text("FORWARD PROPAGATION", font_size=24, weight=BOLD, color=YELLOW)
        title.to_edge(UP, buff=0.5)
        
        subtitle = Text("Watch the wave flow through connections and neurons", font_size=16, color=YELLOW)
        subtitle.next_to(title, DOWN, buff=0.2)
        
        self.play(Write(title), Write(subtitle))
        self.wait(1)
        
        # Store original data for all neurons
        neuron_data = []
        for layer_idx, layer in enumerate(self.neurons):
            for neuron in layer:
                x_pos = neuron.get_center()[0]
                original_color = self.layer_colors[layer_idx]
                neuron_data.append({
                    'neuron': neuron, 
                    'x_pos': x_pos, 
                    'layer_color': original_color,
                    'target_activation': np.random.uniform(0.4, 1.0)
                })
        
        # Sort by x-position for left-to-right wave
        neuron_data.sort(key=lambda x: x['x_pos'])
        
        # Calculate wave parameters
        min_x = min(data['x_pos'] for data in neuron_data)
        max_x = max(data['x_pos'] for data in neuron_data)
        
        # Create wave propagation using multiple animation steps
        total_time = 4.0
        num_steps = 25
        step_time = total_time / num_steps
        
        # Wave parameters
        wave_width = (max_x - min_x) * 0.5  # Width of activation wave
        wave_speed = (max_x - min_x) / total_time
        
        # Animate wave propagation step by step
        for step in range(num_steps + 8):  # Extra steps to complete the wave
            current_time = step * step_time
            wave_center = min_x + wave_speed * current_time
            
            # Update all neurons for this time step
            neuron_animations = []
            connection_animations = []
            
            for data in neuron_data:
                neuron = data['neuron']
                x_pos = data['x_pos']
                base_color = data['layer_color']
                target_activation = data['target_activation']
                
                # Calculate wave activation
                distance = abs(x_pos - wave_center)
                
                if distance <= wave_width:
                    # In the wave - use cosine for smooth activation
                    wave_intensity = 0.5 * (1 + np.cos(np.pi * distance / wave_width))
                    activation = wave_intensity * target_activation
                elif x_pos < wave_center - wave_width:
                    # Wave has passed - keep activated
                    activation = target_activation
                else:
                    # Wave hasn't reached - keep dim
                    activation = 0.1
                
                # Create animation for this neuron
                neuron_animations.append(
                    neuron.animate.set_fill(base_color, opacity=activation)
                )
            
            # Animate connections between layers
            for layer_idx in range(len(self.layers) - 1):
                source_layer_x = self.neurons[layer_idx][0].get_center()[0]
                target_layer_x = self.neurons[layer_idx + 1][0].get_center()[0]
                connection_center_x = (source_layer_x + target_layer_x) / 2
                
                # Check if wave is affecting this connection layer
                connection_distance = abs(connection_center_x - wave_center)
                
                for source_idx in range(len(self.neurons[layer_idx])):
                    for target_idx in range(len(self.neurons[layer_idx + 1])):
                        connection = self.all_edges[layer_idx][source_idx][target_idx]
                        
                        if connection_distance <= wave_width:
                            # Connection is in the wave
                            connection_intensity = 0.5 * (1 + np.cos(np.pi * connection_distance / wave_width))
                            weight = np.random.uniform(0.3, 1.0)
                            connection_animations.append(
                                connection.animate.set_stroke(
                                    color=YELLOW,
                                    width=weight * 2.0 + 0.5,
                                    opacity=connection_intensity * 0.8
                                )
                            )
                        elif connection_center_x < wave_center - wave_width:
                            # Wave has passed - dim the connections
                            connection_animations.append(
                                connection.animate.set_stroke(
                                    color=interpolate_color(GREY, BLUE, 0.3),
                                    width=0.8,
                                    opacity=0.3
                                )
                            )
                        else:
                            # Wave hasn't reached - keep original
                            connection_animations.append(
                                connection.animate.set_stroke(
                                    color=GREY,
                                    width=0.5,
                                    opacity=0.15
                                )
                            )
            
            # Play all animations for this step
            all_animations = neuron_animations + connection_animations
            if all_animations:
                self.play(
                    AnimationGroup(*all_animations),
                    run_time=step_time * 0.7  # Faster for smoothness
                )
        
        # Hold final state briefly
        self.wait(1)
        
        # Reset connections to normal
        reset_animations = []
        for layer_idx in range(len(self.layers) - 1):
            for source_idx in range(len(self.neurons[layer_idx])):
                for target_idx in range(len(self.neurons[layer_idx + 1])):
                    connection = self.all_edges[layer_idx][source_idx][target_idx]
                    reset_animations.append(
                        connection.animate.set_stroke(
                            color=GREY,
                            width=0.5,
                            opacity=0.15
                        )
                    )
        
        self.play(AnimationGroup(*reset_animations), run_time=1)
        
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
