from Solitare import SloitareGame
game = SloitareGame()
game.show_stock_and_waste()
game.draw_Card()

# Try to move the drawn card to first tableau pile
game.move_waste_to_tableau(0)
