from Solitare import SloitareGame
game = SloitareGame()
game.show_tableau()
game.show_stock_and_waste()
print("\nDrawing 3 cards...\n")
game.draw_Card()
game.draw_Card()
game.draw_Card()
game.show_stock_and_waste()