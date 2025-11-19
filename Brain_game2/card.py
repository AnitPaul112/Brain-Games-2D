

# Unique Card Game with Tkinter GUI (Human vs Computer)
import random
import tkinter as tk
from tkinter import messagebox

class Card:
	def __init__(self, suit, value):
		self.suit = suit
		self.value = value
	def __str__(self):
		return f"{self.value} of {self.suit}"


class UniqueCardGameGUI:
	SUITS = ['Stars', 'Moons', 'Suns', 'Comets']
	VALUES = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Nova', 'Quasar', 'Black Hole']
	SUIT_COLORS = {
		'Stars': '#FFD700',   # Gold
		'Moons': '#B0C4DE',   # LightSteelBlue
		'Suns': '#FFA500',    # Orange
		'Comets': '#87CEEB'   # SkyBlue
	}

	def __init__(self, root):
		self.root = root
		self.root.title("Unique Card Game (Human vs Computer)")
		self.deck = self.create_deck()
		self.hands = {'You': [], 'Computer': []}
		self.scores = {'You': 0, 'Computer': 0}
		self.status_var = tk.StringVar()
		self.table = {}
		self.deal()
		self.create_widgets()
		self.update_hand()

	def create_deck(self):
		deck = [Card(suit, value) for suit in self.SUITS for value in self.VALUES]
		random.shuffle(deck)
		return deck

	def deal(self, cards_per_player=5):
		for _ in range(cards_per_player):
			for player in self.hands:
				if self.deck:
					self.hands[player].append(self.deck.pop())

	def create_widgets(self):
		self.status_label = tk.Label(self.root, textvariable=self.status_var, font=("Arial", 14))
		self.status_label.pack(pady=10)

		self.hand_canvas = tk.Canvas(self.root, width=700, height=160, bg="#2e2e2e", highlightthickness=0)
		self.hand_canvas.pack(pady=10)

		self.hand_canvas.bind("<Button-1>", self.on_card_click)

		self.played_canvas = tk.Canvas(self.root, width=400, height=120, bg="#f0f0f0", highlightthickness=0)
		self.played_canvas.pack(pady=10)

		self.score_label = tk.Label(self.root, text="", font=("Arial", 12))
		self.score_label.pack(pady=10)

	def update_hand(self):
		self.hand_canvas.delete("all")
		self.status_var.set("Your turn! Click a card to play.")
		card_w, card_h = 100, 140
		spacing = 20
		for idx, card in enumerate(self.hands['You']):
			x = spacing + idx * (card_w + spacing)
			y = 10
			self.draw_card(self.hand_canvas, x, y, card_w, card_h, card, idx)
		self.update_score()
		self.played_canvas.delete("all")

	def draw_card(self, canvas, x, y, w, h, card, idx=None):
		color = self.SUIT_COLORS.get(card.suit, "#ffffff")
		rect = canvas.create_rectangle(x, y, x + w, y + h, fill=color, outline="#333", width=3, tags=(f"card_{idx}" if idx is not None else ""))
		canvas.create_text(x + w/2, y + 30, text=card.value, font=("Arial", 18, "bold"), fill="#222")
		canvas.create_text(x + w/2, y + h - 30, text=card.suit, font=("Arial", 14), fill="#444")
		# For click detection, store card index in tag
		if idx is not None:
			canvas.tag_bind(f"card_{idx}", "<Button-1>", lambda e, i=idx: self.play_card(i))

	def on_card_click(self, event):
		# Not used, handled by tag_bind
		pass

	def play_card(self, idx):
		your_card = self.hands['You'].pop(idx)
		self.table['You'] = your_card
		# Computer plays random card
		comp_card = random.choice(self.hands['Computer'])
		self.hands['Computer'].remove(comp_card)
		self.table['Computer'] = comp_card
		self.show_played_cards()
		winner = self.determine_winner(self.table)
		self.scores[winner] += 1
		self.status_var.set(f"{winner} wins this round!")
		self.root.after(1500, self.next_round)

	def show_played_cards(self):
		self.played_canvas.delete("all")
		card_w, card_h = 100, 140
		# Draw your card
		self.draw_card(self.played_canvas, 40, 10, card_w, card_h, self.table['You'])
		self.played_canvas.create_text(90, 160, text="You", font=("Arial", 12))
		# Draw computer card
		self.draw_card(self.played_canvas, 260, 10, card_w, card_h, self.table['Computer'])
		self.played_canvas.create_text(310, 160, text="Computer", font=("Arial", 12))

	def determine_winner(self, table):
		value_order = {v: i for i, v in enumerate(self.VALUES)}
		best_player = None
		best_card = None
		for player, card in table.items():
			if not best_card:
				best_player, best_card = player, card
			else:
				if card.value == 'Black Hole' and best_card.value != 'Nova':
					best_player, best_card = player, card
				elif card.value == 'Nova' and best_card.value == 'Black Hole':
					best_player, best_card = player, card
				elif value_order[card.value] > value_order[best_card.value]:
					best_player, best_card = player, card
		return best_player

	def next_round(self):
		self.table = {}
		if self.is_game_over():
			self.end_game()
		else:
			self.update_hand()

	def is_game_over(self):
		return all(len(hand) == 0 for hand in self.hands.values())

	def update_score(self):
		text = f"Scores - You: {self.scores['You']} | Computer: {self.scores['Computer']}"
		self.score_label.config(text=text)

	def end_game(self):
		if self.scores['You'] > self.scores['Computer']:
			msg = "Congratulations! You win!"
		elif self.scores['You'] < self.scores['Computer']:
			msg = "Computer wins! Better luck next time."
		else:
			msg = "It's a tie!"
		messagebox.showinfo("Game Over", f"Game Over!\n{msg}\nFinal Scores:\nYou: {self.scores['You']}\nComputer: {self.scores['Computer']}")
		self.root.destroy()

def main():
	root = tk.Tk()
	app = UniqueCardGameGUI(root)
	root.mainloop()

if __name__ == "__main__":
	main()
