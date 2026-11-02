from manimlib import *
import numpy as np

class BackpropGLVisualization(Scene):
    def construct(self):
        # Neural network architecture
        self.layers = [3, 4, 2]  # 3 inputs, 4 hidden neurons, 2 outputs
        self.learning_rate = 0.3
        
        # Color scheme for different layers
        self.colors = {
            'input': BLUE_B,
            'hidden': GREEN_B, 
            'output': RED_B,
            'forward': YELLOW,
            'backward': ORANGE,
            'gradient': PURPLE,
            'loss': RED_A
        }
        
        # Initialize network parameters
        self.setup_network()
        
        # Create the main visualization
        self.create_scene()

    def setup_network(self):
        """Initialize weights, biases, and training data"""
        np.random.seed(42)  # For reproducible results
        
        # Initialize weights and biases
        self.weights = []
        self.biases = []
        
        for i in range(len(self.layers) - 1):
            w = np.random.randn(self.layers[i+1], self.layers[i]) * 0.5
            b = np.random.randn(self.layers[i+1]) * 0.1
            self.weights.append(w)
            self.biases.append(b)
        
        # Training example
        self.input_data = np.array([0.8, 0.5, 0.2])
        self.target_output = np.array([1.0, 0.0])
        
        # Store network activations
        self.activations = []
        self.z_values = []  # Pre-activation values

    def create_scene(self):
        """Main scene construction"""
        # Title
        title = Text("BACKPROPAGATION VISUALIZATION", 
                    font_size=36, font="Arial", color=WHITE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # Create network visualization
        network_group = self.create_network_visual()
        self.wait(1)
        
        # Show training data
        self.display_training_data()
        self.wait(1)
        
        # Forward pass with step-by-step computation
        self.animate_forward_pass()
        self.wait(1)
        
        # Calculate and show loss
        self.show_loss_calculation()
        self.wait(1)
        
        # Backpropagation with gradient visualization
        self.animate_backpropagation()
        self.wait(1)
        
        # Multiple training iterations
        self.training_iterations()
        
        self.wait(2)

    def create_network_visual(self):
        """Create the visual representation of the neural network"""
        self.neurons = []
        self.neuron_labels = []
        self.connections = VGroup()
        self.weight_displays = VGroup()
        
        # Network layout parameters
        layer_spacing = 4
        neuron_radius = 0.25
        
        # Create neurons for each layer
        for layer_idx, layer_size in enumerate(self.layers):
            layer_neurons = VGroup()
            layer_labels = VGroup()
            
            # Vertical spacing for neurons in this layer
            if layer_size > 1:
                y_positions = np.linspace(-1.5, 1.5, layer_size)
            else:
                y_positions = [0]
            
            for neuron_idx in range(layer_size):
                # Create neuron circle
                neuron = Circle(
                    radius=neuron_radius,
                    fill_opacity=0.8,
                    stroke_width=2,
                    stroke_color=WHITE
                )
                
                # Set color based on layer type
                if layer_idx == 0:
                    neuron.set_fill(self.colors['input'])
                elif layer_idx == len(self.layers) - 1:
                    neuron.set_fill(self.colors['output'])
                else:
                    neuron.set_fill(self.colors['hidden'])
                
                # Position neuron
                x_pos = (layer_idx - 1) * layer_spacing
                y_pos = y_positions[neuron_idx]
                neuron.move_to([x_pos, y_pos, 0])
                
                # Create activation value label
                if layer_idx == 0:
                    value = self.input_data[neuron_idx]
                else:
                    value = 0.0
                
                label = DecimalNumber(
                    value, 
                    num_decimal_places=2,
                    font_size=18,
                    color=WHITE
                )
                label.move_to(neuron.get_center())
                
                layer_neurons.add(neuron)
                layer_labels.add(label)
            
            self.neurons.append(layer_neurons)
            self.neuron_labels.append(layer_labels)
        
        # Create connections between layers
        for layer_idx in range(len(self.layers) - 1):
            current_layer = self.neurons[layer_idx]
            next_layer = self.neurons[layer_idx + 1]
            
            for i, next_neuron in enumerate(next_layer):
                for j, current_neuron in enumerate(current_layer):
                    # Connection line
                    connection = Line(
                        current_neuron.get_center(),
                        next_neuron.get_center(),
                        stroke_width=2,
                        stroke_opacity=0.6,
                        color=GREY
                    )
                    self.connections.add(connection)
                    
                    # Weight value display
                    weight_val = self.weights[layer_idx][i][j]
                    weight_label = DecimalNumber(
                        weight_val,
                        num_decimal_places=2,
                        font_size=10,
                        color=YELLOW_C
                    )
                    
                    # Position weight label
                    midpoint = (current_neuron.get_center() + next_neuron.get_center()) / 2
                    offset = UP * 0.15 if (i + j) % 2 == 0 else DOWN * 0.15
                    weight_label.move_to(midpoint + offset)
                    self.weight_displays.add(weight_label)
        
        # Layer labels
        layer_names = ["INPUT", "HIDDEN", "OUTPUT"]
        self.layer_titles = VGroup()
        
        for i, (neurons, name) in enumerate(zip(self.neurons, layer_names)):
            title = Text(name, font_size=20, color=WHITE, font="Arial")
            title.next_to(neurons, UP, buff=0.5)
            self.layer_titles.add(title)
        
        # Animate network creation
        self.play(Write(self.layer_titles), run_time=1)
        
        for layer in self.neurons:
            self.play(ShowCreation(layer), run_time=0.8)
        
        for labels in self.neuron_labels:
            self.play(Write(labels), run_time=0.5)
        
        self.play(ShowCreation(self.connections), run_time=1.5)
        self.play(Write(self.weight_displays), run_time=1)
        
        return VGroup(*self.neurons, *self.neuron_labels, 
                     self.connections, self.weight_displays, self.layer_titles)

    def display_training_data(self):
        """Show the training data being used"""
        data_box = Rectangle(width=3, height=1.5, color=WHITE, stroke_width=2)
        data_box.to_corner(UL, buff=0.5)
        
        data_title = Text("TRAINING DATA", font_size=16, font="Arial", color=WHITE)
        data_title.next_to(data_box.get_top(), DOWN, buff=0.1)
        
        input_text = Text(f"Input: [{self.input_data[0]:.1f}, {self.input_data[1]:.1f}, {self.input_data[2]:.1f}]",
                         font_size=12, color=self.colors['input'], font="Arial")
        target_text = Text(f"Target: [{self.target_output[0]:.1f}, {self.target_output[1]:.1f}]",
                          font_size=12, color=self.colors['output'], font="Arial")
        
        input_text.next_to(data_title, DOWN, buff=0.1)
        target_text.next_to(input_text, DOWN, buff=0.1)
        
        self.data_display = VGroup(data_box, data_title, input_text, target_text)
        self.play(ShowCreation(self.data_display), run_time=1.5)

    def animate_forward_pass(self):
        """Animate the forward pass with mathematical details"""
        forward_title = Text("FORWARD PASS", font_size=24, font="Arial", color=self.colors['forward'])
        forward_title.to_edge(DOWN, buff=0.5)
        self.play(Write(forward_title))
        
        # Initialize activations list
        self.activations = [self.input_data.copy()]
        self.z_values = []
        
        # Process each layer
        for layer_idx in range(len(self.layers) - 1):
            # Highlight current layer connections
            current_connections = self.highlight_layer_connections(layer_idx, self.colors['forward'])
            
            # Calculate layer output
            z = np.dot(self.weights[layer_idx], self.activations[layer_idx]) + self.biases[layer_idx]
            a = self.sigmoid(z)
            
            self.z_values.append(z)
            self.activations.append(a)
            
            # Update neuron values with animation
            for i, activation in enumerate(a):
                new_label = DecimalNumber(
                    activation,
                    num_decimal_places=2,
                    font_size=18,
                    color=WHITE
                )
                new_label.move_to(self.neurons[layer_idx + 1][i].get_center())
                
                self.play(
                    Transform(self.neuron_labels[layer_idx + 1][i], new_label),
                    self.neurons[layer_idx + 1][i].animate.set_fill(self.colors['forward'], opacity=1.0),
                    run_time=0.5
                )
                
                # Reset neuron color
                self.play(
                    self.neurons[layer_idx + 1][i].animate.set_fill(
                        self.colors['output'] if layer_idx + 1 == len(self.layers) - 1 else self.colors['hidden'],
                        opacity=0.8
                    ),
                    run_time=0.2
                )
            
            self.play(FadeOut(current_connections), run_time=0.3)
        
        self.play(FadeOut(forward_title))

    def show_loss_calculation(self):
        """Calculate and display the loss function"""
        loss_title = Text("LOSS CALCULATION", font_size=24, font="Arial", color=self.colors['loss'])
        loss_title.to_edge(DOWN, buff=0.5)
        
        # Calculate Mean Squared Error
        predictions = self.activations[-1]
        mse_loss = 0.5 * np.sum((predictions - self.target_output) ** 2)
        
        # Display loss equation and value
        loss_eq = Text("L = 0.5 * sum((y_i - y_hat_i)^2)", font_size=20, color=WHITE, font="Arial")
        loss_value = Text(f"Loss = {mse_loss:.4f}", font_size=18, color=self.colors['loss'], font="Arial")
        
        loss_eq.next_to(loss_title, UP, buff=0.3)
        loss_value.next_to(loss_eq, UP, buff=0.2)
        
        self.loss_display = VGroup(loss_title, loss_eq, loss_value)
        self.play(Write(self.loss_display), run_time=2)
        
        # Store loss for later use
        self.current_loss = mse_loss

    def animate_backpropagation(self):
        """Animate the backpropagation process with gradient visualization"""
        backprop_title = Text("BACKPROPAGATION", font_size=24, font="Arial", color=self.colors['backward'])
        backprop_title.to_edge(DOWN, buff=0.5)
        
        self.play(
            Transform(self.loss_display[0], backprop_title),
            FadeOut(self.loss_display[1:])
        )
        
        # Calculate gradients
        gradients = []
        
        # Output layer error
        output_error = self.activations[-1] - self.target_output
        output_gradient = output_error * self.sigmoid_derivative(self.z_values[-1])
        gradients.append(output_gradient)
        
        # Backpropagate through hidden layers
        for layer_idx in range(len(self.layers) - 2, 0, -1):
            error = np.dot(self.weights[layer_idx].T, gradients[-1])
            gradient = error * self.sigmoid_derivative(self.z_values[layer_idx - 1])
            gradients.append(gradient)
        
        gradients.reverse()
        
        # Visualize gradient flow
        for layer_idx in range(len(self.layers) - 1, 0, -1):
            # Create gradient arrows
            gradient_arrows = self.create_gradient_arrows(layer_idx)
            
            # Highlight neurons with error signals
            for neuron in self.neurons[layer_idx]:
                self.play(
                    neuron.animate.set_fill(self.colors['backward'], opacity=1.0),
                    run_time=0.2
                )
            
            self.play(ShowCreation(gradient_arrows), run_time=1)
            
            # Reset neuron colors and remove arrows
            layer_color = self.colors['output'] if layer_idx == len(self.layers) - 1 else self.colors['hidden']
            for neuron in self.neurons[layer_idx]:
                self.play(
                    neuron.animate.set_fill(layer_color, opacity=0.8),
                    run_time=0.1
                )
            
            self.play(FadeOut(gradient_arrows), run_time=0.3)
        
        # Update weights
        self.update_weights(gradients)
        
        self.play(FadeOut(backprop_title))

    def training_iterations(self):
        """Show multiple training iterations"""
        iteration_title = Text("TRAINING ITERATIONS", font_size=24, font="Arial", color=BLUE_A)
        iteration_title.to_edge(DOWN, buff=0.5)
        self.play(Write(iteration_title))
        
        losses = [self.current_loss]
        
        # Run 3 more iterations
        for iteration in range(3):
            iter_text = Text(f"Iteration {iteration + 2}", font_size=18, color=YELLOW_A, font="Arial")
            iter_text.next_to(iteration_title, UP, buff=0.2)
            self.play(Write(iter_text))
            
            # Quick forward and backward pass
            self.quick_forward_backward_pass()
            
            # Calculate new loss
            predictions = self.activations[-1]
            new_loss = 0.5 * np.sum((predictions - self.target_output) ** 2)
            losses.append(new_loss)
            
            # Update loss display
            loss_text = Text(f"Loss: {new_loss:.4f}", font_size=16, color=self.colors['loss'], font="Arial")
            loss_text.next_to(iter_text, UP, buff=0.1)
            self.play(Write(loss_text), run_time=0.5)
            
            self.play(FadeOut(iter_text), FadeOut(loss_text), run_time=0.3)
        
        # Show final results
        final_text = Text("TRAINING COMPLETE!", font_size=20, font="Arial", color=GREEN_A)
        improvement_text = Text(f"Loss improved from {losses[0]:.4f} to {losses[-1]:.4f}", 
                               font_size=16, color=GREEN_B, font="Arial")
        
        final_text.next_to(iteration_title, UP, buff=0.2)
        improvement_text.next_to(final_text, UP, buff=0.1)
        
        self.play(
            Write(final_text),
            Write(improvement_text),
            run_time=2
        )

    # Helper methods
    def sigmoid(self, x):
        """Sigmoid activation function"""
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))  # Clip to prevent overflow
    
    def sigmoid_derivative(self, x):
        """Derivative of sigmoid function"""
        s = self.sigmoid(x)
        return s * (1 - s)
    
    def highlight_layer_connections(self, layer_idx, color):
        """Highlight connections between specific layers"""
        highlighted_connections = VGroup()
        
        connection_idx = 0
        for l in range(len(self.layers) - 1):
            for i in range(self.layers[l + 1]):
                for j in range(self.layers[l]):
                    if l == layer_idx:
                        connection = Line(
                            self.neurons[l][j].get_center(),
                            self.neurons[l + 1][i].get_center(),
                            stroke_width=4,
                            stroke_color=color,
                            stroke_opacity=0.8
                        )
                        highlighted_connections.add(connection)
                    connection_idx += 1
        
        self.play(ShowCreation(highlighted_connections), run_time=1)
        return highlighted_connections
    
    def create_gradient_arrows(self, layer_idx):
        """Create arrows showing gradient flow"""
        arrows = VGroup()
        
        if layer_idx > 0:
            for i in range(self.layers[layer_idx]):
                for j in range(self.layers[layer_idx - 1]):
                    arrow = Arrow(
                        self.neurons[layer_idx][i].get_center(),
                        self.neurons[layer_idx - 1][j].get_center(),
                        stroke_width=2,
                        color=self.colors['gradient'],
                        buff=0.25
                    )
                    arrows.add(arrow)
        
        return arrows
    
    def update_weights(self, gradients):
        """Update network weights based on gradients"""
        weight_idx = 0
        
        for layer_idx in range(len(self.layers) - 1):
            for i in range(self.layers[layer_idx + 1]):
                for j in range(self.layers[layer_idx]):
                    # Calculate weight update
                    gradient = gradients[layer_idx][i] * self.activations[layer_idx][j]
                    old_weight = self.weights[layer_idx][i][j]
                    new_weight = old_weight - self.learning_rate * gradient
                    
                    # Update stored weight
                    self.weights[layer_idx][i][j] = new_weight
                    
                    # Update display
                    new_weight_display = DecimalNumber(
                        new_weight,
                        num_decimal_places=2,
                        font_size=10,
                        color=self.colors['gradient']
                    )
                    new_weight_display.move_to(self.weight_displays[weight_idx].get_center())
                    
                    self.play(
                        Transform(self.weight_displays[weight_idx], new_weight_display),
                        run_time=0.1
                    )
                    
                    weight_idx += 1
    
    def quick_forward_backward_pass(self):
        """Quick version of forward and backward pass for iterations"""
        # Forward pass
        self.activations = [self.input_data.copy()]
        self.z_values = []
        
        for layer_idx in range(len(self.layers) - 1):
            z = np.dot(self.weights[layer_idx], self.activations[layer_idx]) + self.biases[layer_idx]
            a = self.sigmoid(z)
            
            self.z_values.append(z)
            self.activations.append(a)
            
            # Update displays
            for i, activation in enumerate(a):
                new_label = DecimalNumber(
                    activation,
                    num_decimal_places=2,
                    font_size=18,
                    color=WHITE
                )
                new_label.move_to(self.neurons[layer_idx + 1][i].get_center())
                
                self.play(
                    Transform(self.neuron_labels[layer_idx + 1][i], new_label),
                    run_time=0.1
                )
        
        # Quick backward pass (just update weights)
        gradients = []
        output_error = self.activations[-1] - self.target_output
        output_gradient = output_error * self.sigmoid_derivative(self.z_values[-1])
        gradients.append(output_gradient)
        
        for layer_idx in range(len(self.layers) - 2, 0, -1):
            error = np.dot(self.weights[layer_idx].T, gradients[-1])
            gradient = error * self.sigmoid_derivative(self.z_values[layer_idx - 1])
            gradients.append(gradient)
        
        gradients.reverse()
        self.update_weights(gradients) 