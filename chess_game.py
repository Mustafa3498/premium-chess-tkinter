import tkinter as tk
from tkinter import messagebox
import random
import time

class ChessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mustafa's Ultimate Chess")
        self.root.configure(bg="#1E1E1E")
        self.root.resizable(False, False)
        
        # Colors
        self.light_square = "#F0D9B5"
        self.dark_square = "#B58863"
        self.highlight_select = "#829769" 
        self.highlight_valid = "#FFD1A9"  
        self.hover_color = "#E1C49D"
        
        # Game Mode
        self.game_mode = None  # "Single" or "Two"
        self.bot_thinking = False
        
        # Frames
        self.menu_frame = None
        self.game_frame = None
        
        # Start with Home Page
        self.show_home_page()

    # --- HOME PAGE UI ---
    def show_home_page(self):
        if self.game_frame:
            self.game_frame.destroy()
            
        self.menu_frame = tk.Frame(self.root, bg="#1E1E1E", padx=50, pady=50)
        self.menu_frame.pack()
        
        # Title
        title_label = tk.Label(
            self.menu_frame, 
            text="CHESS CHAMPION", 
            font=("Segoe UI", 28, "bold"), 
            bg="#1E1E1E", 
            fg="#F0D9B5"
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = tk.Label(
            self.menu_frame, 
            text="Developed by Mustafa", 
            font=("Segoe UI", 12, "italic"), 
            bg="#1E1E1E", 
            fg="#888888"
        )
        subtitle_label.pack(pady=(0, 40))
        
        # Buttons
        btn_style = {
            "font": ("Segoe UI", 14, "bold"),
            "width": 20,
            "height": 2,
            "bd": 0,
            "cursor": "hand2",
            "activebackground": "#829769",
            "activeforeground": "#FFFFFF"
        }
        
        single_btn = tk.Button(
            self.menu_frame, 
            text="👤 Single Player (vs Bot)", 
            bg="#B58863", 
            fg="#FFFFFF", 
            command=lambda: self.start_game("Single"),
            **btn_style
        )
        single_btn.pack(pady=10)
        
        two_btn = tk.Button(
            self.menu_frame, 
            text="👥 Two Players (Local)", 
            bg="#829769", 
            fg="#FFFFFF", 
            command=lambda: self.start_game("Two"),
            **btn_style
        )
        two_btn.pack(pady=10)
        
        exit_btn = tk.Button(
            self.menu_frame, 
            text="❌ Exit Game", 
            bg="#3D3D3D", 
            fg="#DDDDDD", 
            command=self.root.quit,
            **btn_style
        )
        exit_btn.pack(pady=(30, 0))

    # --- GAMEPLAY UI ---
    def start_game(self, mode):
        self.game_mode = mode
        self.menu_frame.destroy()
        
        # Initialize board state
        self.board = [
            ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
            ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"],
            ["", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", ""],
            ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"],
            ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]
        ]
        self.turn = "White"
        self.selected_piece = None
        self.selected_pos = None
        self.buttons = [[None for _ in range(8)] for _ in range(8)]
        
        # Main Game Container
        self.game_frame = tk.Frame(self.root, bg="#1E1E1E")
        self.game_frame.pack(padx=10, pady=10)
        
        # Board Grid Frame
        self.grid_frame = tk.Frame(self.game_frame, bg="#1E1E1E", bd=4, relief="ridge")
        self.grid_frame.pack()
        
        self.create_board()
        
        # Footer Frame (Status + Back button)
        footer_frame = tk.Frame(self.game_frame, bg="#1E1E1E", pady=10)
        footer_frame.pack(fill="x")
        
        self.status_label = tk.Label(
            footer_frame, 
            text="White's Turn — Choose a piece to move", 
            font=("Segoe UI", 12, "bold"), 
            bg="#1E1E1E", 
            fg="#FFFFFF"
        )
        self.status_label.pack(side="left", padx=10)
        
        back_btn = tk.Button(
            footer_frame,
            text="🏠 Menu",
            font=("Segoe UI", 10, "bold"),
            bg="#3D3D3D",
            fg="#FFFFFF",
            bd=0,
            padx=15,
            pady=5,
            command=self.show_home_page
        )
        back_btn.pack(side="right", padx=10)

    def create_board(self):
        for r in range(8):
            for c in range(8):
                bg_color = self.light_square if (r + c) % 2 == 0 else self.dark_square
                piece_color = "#FFFFFF" if self.board[r][c] in ["♙", "♖", "♘", "♗", "♕", "♔"] else "#1E1E1E"
                
                btn = tk.Button(
                    self.grid_frame, 
                    text=self.board[r][c], 
                    font=("Segoe UI", 26, "bold"),
                    bg=bg_color, 
                    activebackground=self.highlight_select,
                    fg=piece_color,
                    width=3, 
                    height=1,
                    bd=0,
                    relief="flat",
                    command=lambda row=r, col=c: self.click_square(row, col)
                )
                btn.grid(row=r, column=c, padx=1, pady=1)
                
                btn.bind("<Enter>", lambda e, button=btn, row=r, col=c: self.on_hover(button, row, col))
                btn.bind("<Leave>", lambda e, button=btn, row=r, col=c: self.on_leave(button, row, col))
                
                self.buttons[r][c] = btn

    def on_hover(self, btn, r, c):
        current_bg = btn.cget("bg")
        if current_bg not in [self.highlight_select, self.highlight_valid]:
            btn.config(bg=self.hover_color if (r + c) % 2 == 0 else "#A07550")

    def on_leave(self, btn, r, c):
        current_bg = btn.cget("bg")
        if current_bg not in [self.highlight_select, self.highlight_valid]:
            bg_color = self.light_square if (r + c) % 2 == 0 else self.dark_square
            btn.config(bg=bg_color)

    def get_color(self, piece):
        if not piece: return None
        return "White" if piece in ["♙", "♖", "♘", "♗", "♕", "♔"] else "Black"

    def is_path_clear(self, start, end):
        r1, c1 = start
        r2, c2 = end
        dr = 1 if r2 > r1 else (-1 if r2 < r1 else 0)
        dc = 1 if c2 > c1 else (-1 if c2 < c1 else 0)
        
        curr_r, curr_c = r1 + dr, c1 + dc
        while (curr_r, curr_c) != (r2, c2):
            if self.board[curr_r][curr_c] != "":
                return False
            curr_r += dr
            curr_c += dc
        return True

    def is_valid_move(self, start, end, piece):
        r1, c1 = start
        r2, c2 = end
        target_piece = self.board[r2][c2]
        
        if self.get_color(piece) == self.get_color(target_piece):
            return False

        dr = abs(r2 - r1)
        dc = abs(c2 - c1)

        # 1. PAWN
        if piece in ["♙", "♟"]:
            direction = -1 if piece == "♙" else 1
            start_row = 6 if piece == "♙" else 1
            
            if c1 == c2 and target_piece == "":
                if r2 - r1 == direction:
                    return True
                if r1 == start_row and r2 - r1 == 2 * direction and self.board[r1 + direction][c1] == "":
                    return True
            elif dc == 1 and r2 - r1 == direction and target_piece != "":
                return True
            return False

        # 2. ROOK
        elif piece in ["♖", "♜"]:
            if r1 == r2 or c1 == c2:
                return self.is_path_clear(start, end)
            return False

        # 3. KNIGHT
        elif piece in ["♘", "♞"]:
            return (dr == 2 and dc == 1) or (dr == 1 and dc == 2)

        # 4. BISHOP
        elif piece in ["♗", "♝"]:
            if dr == dc:
                return self.is_path_clear(start, end)
            return False

        # 5. QUEEN
        elif piece in ["♕", "♛"]:
            if (r1 == r2 or c1 == c2) or (dr == dc):
                return self.is_path_clear(start, end)
            return False

        # 6. KING
        elif piece in ["♔", "♚"]:
            return dr <= 1 and dc <= 1

        return False

    def highlight_possible_moves(self, r, c, piece):
        for target_r in range(8):
            for target_col in range(8):
                if self.is_valid_move((r, c), (target_r, target_col), piece):
                    self.buttons[target_r][target_col].config(bg=self.highlight_valid)

    def click_square(self, r, c):
        if self.bot_thinking:
            return  # Prevent clicking when bot is playing
            
        piece = self.board[r][c]
        
        if self.selected_piece is None:
            if piece == "":
                return
            
            if self.get_color(piece) != self.turn:
                self.status_label.config(text=f"❌ Oh! It's {self.turn}'s Turn!", fg="#FF6B6B")
                return
            
            self.selected_piece = piece
            self.selected_pos = (r, c)
            self.buttons[r][c].config(bg=self.highlight_select)
            self.highlight_possible_moves(r, c, piece)
            
        else:
            if self.selected_pos == (r, c):
                self.reset_board_colors()
                self.selected_piece = None
                self.selected_pos = None
                return
            
            if self.is_valid_move(self.selected_pos, (r, c), self.selected_piece):
                self.execute_move(self.selected_pos, (r, c))
                
                # If Single Player and game is still on, let Bot play
                if self.game_mode == "Single" and self.turn == "Black":
                    self.bot_thinking = True
                    self.status_label.config(text="🤖 Bot is thinking...", fg="#FFD1A9")
                    self.root.after(800, self.make_bot_move) # 0.8 sec delay for realism
            else:
                self.status_label.config(text="❌ Invalid Move! Use Peach-highlighted paths.", fg="#FF6B6B")
                self.selected_piece = None
                self.selected_pos = None
                self.reset_board_colors()

    def execute_move(self, start, end):
        r1, c1 = start
        r2, c2 = end
        piece = self.board[r1][c1]
        
        # Win Condition Check
        if self.board[r2][c2] in ["♔", "♚"]:
            winner = self.turn
            messagebox.showinfo("VICTORY!", f"🎉 Checkmate! {winner} wins!")
            self.show_home_page()
            return

        # Move
        self.board[r2][c2] = piece
        self.board[r1][c1] = ""
        
        # Update GUI
        target_fg = self.buttons[r1][c1].cget("fg")
        self.buttons[r2][c2].config(text=piece, fg=target_fg)
        self.buttons[r1][c1].config(text="")
        
        # Toggle turn
        self.turn = "Black" if self.turn == "White" else "White"
        self.status_label.config(text=f"{self.turn}'s Turn — Choose a piece", fg="#FFFFFF")
        
        self.selected_piece = None
        self.selected_pos = None
        self.reset_board_colors()

    # --- BOT AI LOGIC ---
    def make_bot_move(self):
        all_moves = []
        capture_moves = [] # Priority moves (to kill White pieces)
        
        # 1. Gather all legal moves for Black
        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece and self.get_color(piece) == "Black":
                    for tr in range(8):
                        for tc in range(8):
                            if self.is_valid_move((r, c), (tr, tc), piece):
                                move = ((r, c), (tr, tc))
                                # Check if this move captures a white piece
                                if self.board[tr][tc] != "":
                                    capture_moves.append(move)
                                else:
                                    all_moves.append(move)
        
        # 2. Select best move
        if capture_moves:
            # Prefer capturing white pieces!
            chosen_move = random.choice(capture_moves)
        elif all_moves:
            # Otherwise random move
            chosen_move = random.choice(all_moves)
        else:
            # No moves possible
            messagebox.showinfo("Game Over", "Stalemate or Victory for White!")
            self.show_home_page()
            return
            
        # 3. Execute Bot Move
        start, end = chosen_move
        self.execute_move(start, end)
        self.bot_thinking = False

    def reset_board_colors(self):
        for r in range(8):
            for c in range(8):
                bg_color = self.light_square if (r + c) % 2 == 0 else self.dark_square
                self.buttons[r][c].config(bg=bg_color)

if __name__ == "__main__":
    root = tk.Tk()
    game = ChessGame(root)
    root.mainloop()