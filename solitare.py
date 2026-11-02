from manimlib import *
import random
import time

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.face_up = False
        self.mobject = None
    
    def __str__(self):
        return f"{self.rank}{self.suit}"
    
    def is_red(self):
        return self.suit in ['♥', '♦']
    
    def is_black(self):
        return self.suit in ['♠', '♣']

class SolitaireAnimation(Scene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cards = []
        self.tableau = [[] for _ in range(7)]  # 7 columns
        self.foundation = [[] for _ in range(4)]  # 4 foundation piles
        self.stock = []
        self.waste = []
        
    def get_card_color(self, card):
        """Get consistent color for card text"""
        return "#DC143C" if card.is_red() else "#000000"
    
    def create_deck(self):
        """Create a standard 52-card deck"""
        suits = ['♠', '♥', '♦', '♣']
        ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        
        self.cards = []
        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))
        
        random.shuffle(self.cards)
    
    def create_suit_pattern(self, card, position):
        """Create suit pattern for number cards to look more like real cards"""
        patterns = VGroup()
        # Use consistent color scheme
        text_color = self.get_card_color(card)
        suit_symbol = Text(card.suit, font="Arial", color=text_color)
        suit_symbol.scale(0.15)
        
        # Different patterns based on rank
        if card.rank == '2':
            # Two symbols vertically
            for i, y_offset in enumerate([0.25, -0.25]):
                symbol = suit_symbol.copy()
                if i == 1:
                    symbol.rotate(PI)
                symbol.move_to([position[0], position[1] + y_offset, position[2]])
                patterns.add(symbol)
        elif card.rank == '3':
            # Three symbols vertically
            for i, y_offset in enumerate([0.3, 0, -0.3]):
                symbol = suit_symbol.copy()
                if i == 2:
                    symbol.rotate(PI)
                symbol.move_to([position[0], position[1] + y_offset, position[2]])
                patterns.add(symbol)
        elif card.rank in ['4', '5', '6', '7', '8', '9', '10']:
            # Arranged in columns like real cards
            num = int(card.rank) if card.rank != '10' else 10
            if num >= 4:
                # Four corners
                for x_offset in [-0.15, 0.15]:
                    for y_offset in [0.35, -0.35]:
                        symbol = suit_symbol.copy()
                        if y_offset < 0:
                            symbol.rotate(PI)
                        symbol.move_to([position[0] + x_offset, position[1] + y_offset, position[2]])
                        patterns.add(symbol)
            if num >= 6:
                # Middle left and right
                for x_offset in [-0.15, 0.15]:
                    symbol = suit_symbol.copy()
                    symbol.move_to([position[0] + x_offset, position[1], position[2]])
                    patterns.add(symbol)
            if num >= 8:
                # Additional middle symbols
                for x_offset in [-0.15, 0.15]:
                    symbol = suit_symbol.copy()
                    symbol.rotate(PI)
                    symbol.move_to([position[0] + x_offset, position[1] - 0.175, position[2]])
                    patterns.add(symbol)
            if num >= 10:
                # Top center symbols
                for y_offset in [0.175]:
                    symbol = suit_symbol.copy()
                    symbol.move_to([position[0], position[1] + y_offset, position[2]])
                    patterns.add(symbol)
        
        return patterns

    def create_card_mobject(self, card, position, face_up=True):
        """Create visual representation of a card"""
        if face_up and card:
            # Card background - cream white with black border and rounded corners
            rect = RoundedRectangle(width=0.8, height=1.2, corner_radius=0.08, 
                                  color=BLACK, fill_color="#FFFEF7", fill_opacity=1, stroke_width=3)
            rect.move_to(position)
            
            # Card text colors - use consistent color method
            text_color = self.get_card_color(card)
            
            # Create all text elements relative to card center (position)
            # Top-left rank and suit (larger and bolder)
            top_left_rank = Text(card.rank, font="Arial", color=text_color, weight=BOLD)
            top_left_rank.scale(0.35)
            top_left_rank.move_to(rect.get_center() + [-0.28, 0.48, 0])
            
            top_left_suit = Text(card.suit, font="Arial", color=text_color)
            top_left_suit.scale(0.3)
            top_left_suit.move_to(rect.get_center() + [-0.28, 0.32, 0])
            
            # Bottom-right rank and suit (rotated 180 degrees)
            bottom_right_rank = Text(card.rank, font="Arial", color=text_color, weight=BOLD)
            bottom_right_rank.scale(0.35)
            bottom_right_rank.rotate(PI)
            bottom_right_rank.move_to(rect.get_center() + [0.28, -0.48, 0])
            
            bottom_right_suit = Text(card.suit, font="Arial", color=text_color)
            bottom_right_suit.scale(0.3)
            bottom_right_suit.rotate(PI)
            bottom_right_suit.move_to(rect.get_center() + [0.28, -0.32, 0])
            
            # Center design based on card type
            if card.rank in ['J', 'Q', 'K']:
                # Face cards - large letter with decorative border
                face_bg = Circle(radius=0.25, color=text_color, fill_opacity=0.1, stroke_width=2)
                face_bg.move_to(rect.get_center())
                
                center_text = Text(card.rank, font="Arial", color=text_color, weight=BOLD)
                center_text.scale(1.0)
                center_text.move_to(rect.get_center())
                
                # Add small suit symbols around the letter
                small_suits = VGroup()
                for angle in [0, PI/2, PI, 3*PI/2]:
                    small_suit = Text(card.suit, font="Arial", color=text_color)
                    small_suit.scale(0.15)
                    x_offset = 0.35 * np.cos(angle)
                    y_offset = 0.35 * np.sin(angle)
                    small_suit.move_to(rect.get_center() + [x_offset, y_offset, 0])
                    small_suits.add(small_suit)
                
                card_group = VGroup(rect, top_left_rank, top_left_suit, 
                                  bottom_right_rank, bottom_right_suit, 
                                  face_bg, center_text, small_suits)
            elif card.rank == 'A':
                # Ace gets a very large suit symbol in center
                center_suit = Text(card.suit, font="Arial", color=text_color)
                center_suit.scale(1.2)
                center_suit.move_to(rect.get_center())
                card_group = VGroup(rect, top_left_rank, top_left_suit, 
                                  bottom_right_rank, bottom_right_suit, center_suit)
            else:
                # Number cards get realistic suit patterns
                suit_pattern = self.create_suit_pattern(card, rect.get_center())
                card_group = VGroup(rect, top_left_rank, top_left_suit, 
                                  bottom_right_rank, bottom_right_suit, suit_pattern)
        else:
            # Face down card - more elaborate back design
            rect = RoundedRectangle(width=0.8, height=1.2, corner_radius=0.08,
                                  color=BLACK, fill_color="#1E3A8A", fill_opacity=1, stroke_width=3)
            rect.move_to(position)
            
            # Decorative border
            inner_rect = RoundedRectangle(width=0.65, height=1.05, corner_radius=0.05,
                                        color=WHITE, fill_opacity=0, stroke_width=2)
            inner_rect.move_to(rect.get_center())
            
            # Central pattern
            center_pattern = Text("♠♥♦♣", font="Arial", color=WHITE)
            center_pattern.scale(0.25)
            center_pattern.move_to(rect.get_center())
            
            # Corner decorations
            corners = VGroup()
            for x_offset, y_offset in [(-0.25, 0.4), (0.25, 0.4), (-0.25, -0.4), (0.25, -0.4)]:
                corner_dot = Circle(radius=0.03, color=WHITE, fill_opacity=1)
                corner_dot.move_to(rect.get_center() + [x_offset, y_offset, 0])
                corners.add(corner_dot)
            
            card_group = VGroup(rect, inner_rect, center_pattern, corners)
        
        card.mobject = card_group
        return card_group
    
    def deal_initial_layout(self):
        """Deal cards in standard solitaire layout"""
        card_index = 0
        
        # Deal tableau (7 columns, increasing cards per column)
        for col in range(7):
            x_pos = -4.5 + col * 1.3
            for row in range(col + 1):
                if card_index < len(self.cards):
                    card = self.cards[card_index]
                    y_pos = 2 - row * 0.3
                    
                    # Only top card is face up
                    face_up = (row == col)
                    card.face_up = face_up
                    
                    card_mob = self.create_card_mobject(card, [x_pos, y_pos, 0], face_up)
                    self.tableau[col].append(card)
                    self.add(card_mob)
                    
                    card_index += 1
        
        # Remaining cards go to stock pile
        stock_pos = [-5, -2, 0]
        for i in range(card_index, len(self.cards)):
            card = self.cards[i]
            card.face_up = False
            self.stock.append(card)
            
            if i == card_index:  # Only show top card of stock
                card_mob = self.create_card_mobject(card, stock_pos, False)
                self.add(card_mob)
    
    def can_move_to_foundation(self, card, foundation_pile):
        """Check if card can be moved to foundation"""
        if not foundation_pile:
            return card.rank == 'A'
        
        top_card = foundation_pile[-1]
        if card.suit != top_card.suit:
            return False
        
        ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        return ranks.index(card.rank) == ranks.index(top_card.rank) + 1
    
    def can_move_to_tableau(self, card, tableau_column):
        """Check if card can be moved to tableau column"""
        if not tableau_column:
            return card.rank == 'K'
        
        top_card = tableau_column[-1]
        if not top_card.face_up:
            return False
        
        # Must be opposite color and one rank lower
        if card.is_red() == top_card.is_red():
            return False
        
        ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        return ranks.index(card.rank) == ranks.index(top_card.rank) - 1
    
    def make_auto_move(self):
        """Make an automatic move in the game"""
        # Try to move cards to foundation first
        for col_idx, column in enumerate(self.tableau):
            if column and column[-1].face_up:
                card = column[-1]
                for found_idx, foundation_pile in enumerate(self.foundation):
                    if self.can_move_to_foundation(card, foundation_pile):
                        # Move card to foundation
                        moved_card = column.pop()
                        self.foundation[found_idx].append(moved_card)
                        
                        # Animate the move
                        foundation_pos = [-2 + found_idx * 1.3, 3, 0]
                        self.play(moved_card.mobject.animate.move_to(foundation_pos), run_time=0.8)
                        
                        # Flip next card if available
                        if column and not column[-1].face_up:
                            column[-1].face_up = True
                            new_card_mob = self.create_card_mobject(column[-1], column[-1].mobject.get_center(), True)
                            self.remove(column[-1].mobject)
                            column[-1].mobject = new_card_mob
                            self.add(new_card_mob)
                        
                        return True
        
        # Try to move cards between tableau columns
        for from_col_idx, from_column in enumerate(self.tableau):
            if from_column and from_column[-1].face_up:
                card = from_column[-1]
                for to_col_idx, to_column in enumerate(self.tableau):
                    if from_col_idx != to_col_idx and self.can_move_to_tableau(card, to_column):
                        # Move card
                        moved_card = from_column.pop()
                        to_column.append(moved_card)
                        
                        # Animate the move
                        new_x = -4.5 + to_col_idx * 1.3
                        new_y = 2 - (len(to_column) - 1) * 0.3  # Fix positioning calculation
                        self.play(moved_card.mobject.animate.move_to([new_x, new_y, 0]), run_time=0.8)
                        
                        # Flip next card if available
                        if from_column and not from_column[-1].face_up:
                            from_column[-1].face_up = True
                            new_card_mob = self.create_card_mobject(from_column[-1], from_column[-1].mobject.get_center(), True)
                            self.remove(from_column[-1].mobject)
                            from_column[-1].mobject = new_card_mob
                            self.add(new_card_mob)
                        
                        return True
        
        # Draw from stock if no other moves
        if self.stock:
            card = self.stock.pop()
            card.face_up = True
            self.waste.append(card)
            
            waste_pos = [-3.5, -2, 0]
            new_card_mob = self.create_card_mobject(card, waste_pos, True)
            if card.mobject:
                self.remove(card.mobject)
            card.mobject = new_card_mob
            self.add(new_card_mob)
            return True
        
        # Reset stock from waste if stock is empty
        if not self.stock and self.waste:
            while self.waste:
                card = self.waste.pop()
                card.face_up = False
                self.stock.append(card)
                if card.mobject:
                    self.remove(card.mobject)
            
            # Show new stock pile
            if self.stock:
                stock_pos = [-5, -2, 0]
                card_mob = self.create_card_mobject(self.stock[-1], stock_pos, False)
                self.add(card_mob)
            return True
        
        return False
    
    def construct(self):
        
        # Foundation labels
        foundation_labels = []
        for i in range(4):
            label = Text("♠♥♦♣"[i], font="Arial", color=WHITE)
            label.move_to([-2 + i * 1.3, 3.8, 0])
            foundation_labels.append(label)
            self.add(label)
        
        # Stock and waste labels
        stock_label = Text("STOCK", font="Arial", color=WHITE)
        stock_label.scale(0.5)
        stock_label.move_to([-5, -2.8, 0])
        self.add(stock_label)
        
        waste_label = Text("WASTE", font="Arial", color=WHITE)
        waste_label.scale(0.5)
        waste_label.move_to([-3.5, -2.8, 0])
        self.add(waste_label)
        
        # Game loop
        game_count = 0
        while True:
            game_count += 1
            
            # Show game number
            if hasattr(self, 'game_counter'):
                self.remove(self.game_counter)
            
            self.game_counter = Text(f"GAME {game_count}", font="Arial", color=YELLOW)
            self.game_counter.scale(0.8)
            self.game_counter.move_to([5, 3.5, 0])
            self.add(self.game_counter)
            
            # Clear previous game
            for card in self.cards:
                if card.mobject:
                    self.remove(card.mobject)
            
            # Reset game state
            self.tableau = [[] for _ in range(7)]
            self.foundation = [[] for _ in range(4)]
            self.stock = []
            self.waste = []
            
            # Create new deck and deal
            self.create_deck()
            self.deal_initial_layout()
            
            self.wait(1)
            
            # Play the game
            moves_without_progress = 0
            max_moves = 200  # Prevent infinite loops
            
            for move_count in range(max_moves):
                if self.make_auto_move():
                    moves_without_progress = 0
                    self.wait(0.3)  # Shorter pause between moves
                else:
                    moves_without_progress += 1
                    if moves_without_progress > 10:
                        break
                
                # Check if game is won
                if all(len(pile) == 13 for pile in self.foundation):
                    # Victory animation
                    victory_text = Text("VICTORY!", font="Arial", color=GREEN)
                    victory_text.scale(2)
                    victory_text.move_to([0, 0, 0])
                    self.add(victory_text)
                    self.wait(2)
                    self.remove(victory_text)
                    break
            
            # Brief pause before next game
            self.wait(2)
