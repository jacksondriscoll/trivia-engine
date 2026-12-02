# Verification values:
# menu_panel = 420 x 214
# play/builder buttons = 374 x 54
# exit button = 374 x 44
# logo = 30.5% of visible background width
# subtitle/footer rendered into the background bitmap

import json
import uuid
from datetime import datetime
from pathlib import Path
import tkinter as tk
import ctypes
from tkinter import messagebox

import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageTk

try:
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
        "IHaveAList.PQTriviaEngine"
    )
except Exception:
    pass


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


APP_DIRECTORY = Path(__file__).resolve().parent

QUIZ_DIRECTORY = APP_DIRECTORY / "quizzes"
QUIZ_BANK_FILE = QUIZ_DIRECTORY / "quiz_bank.json"

ASSETS_DIRECTORY = APP_DIRECTORY / "assets"
NBA_LOGO_DIRECTORY = ASSETS_DIRECTORY / "logos" / "nba"
NFL_LOGO_DIRECTORY = ASSETS_DIRECTORY / "logos" / "nfl"

BRANDING_DIRECTORY = ASSETS_DIRECTORY / "branding"

MAIN_LOGO_FILE = BRANDING_DIRECTORY / "i_have_a_list.png"
MAIN_MENU_BG_FILE = BRANDING_DIRECTORY / "main_menu_background.png"

PLAY_ICON_FILE = BRANDING_DIRECTORY / "play_icon.png"
BUILDER_ICON_FILE = BRANDING_DIRECTORY / "builder_icon.png"
EXIT_ICON_FILE = BRANDING_DIRECTORY / "exit_icon.png"
WHITE_CLIPBOARD_ICON_FILE = BRANDING_DIRECTORY / "white_clipboard_icon.png"
PENCIL_ICON_FILE = BRANDING_DIRECTORY / "pencil_icon.png"
APP_ICON_FILE = BRANDING_DIRECTORY / "i_have_a_list.ico"

# Brand colors
COLOR_BG = "#09111d"
COLOR_TOP_BAR = "#142032"
COLOR_PANEL = "#101b2f"
COLOR_PANEL_BORDER = "#425778"
COLOR_BLUE = "#3c72ff"
COLOR_BLUE_HOVER = "#5a88ff"
COLOR_GOLD = "#f3c315"
COLOR_GOLD_HOVER = "#ffd84b"
COLOR_EXIT = "#33445f"
COLOR_EXIT_HOVER = "#445775"
COLOR_TEXT = "#ffffff"
COLOR_MUTED = "#a8b3c4"
COLOR_FOOTER = "#7f8ca3"
COLOR_STRIKE = "#ff315c"
COLOR_STRIKE_BG = "#4b1420"
COLOR_WARNING = "#b3261e"
COLOR_UNFOUND = "#ff8a4c"

# Shared-screen / quiz-bank styling
COLOR_SCREEN_SHADE = 58
COLOR_QUIZ_BANK_PANEL = "#071326"
COLOR_QUIZ_CARD = "#09172b"
COLOR_QUIZ_CARD_BORDER = "#223958"
COLOR_QUIZ_CARD_ACCENT = "#39a5ff"
COLOR_QUIZ_ICON_BG = "#10264b"
COLOR_QUIZ_ICON_BORDER = "#3473d9"
COLOR_QUIZ_MODE = "#3289ff"
COLOR_QUIZ_DETAILS = "#aebbd0"
COLOR_EDIT_BUTTON = "#26354d"
COLOR_EDIT_BUTTON_HOVER = "#344762"
COLOR_EDIT_BORDER = "#4a5d78"


NFL_TEAMS = [
    "Arizona Cardinals",
    "Atlanta Falcons",
    "Baltimore Ravens",
    "Buffalo Bills",
    "Carolina Panthers",
    "Chicago Bears",
    "Cincinnati Bengals",
    "Cleveland Browns",
    "Dallas Cowboys",
    "Denver Broncos",
    "Detroit Lions",
    "Green Bay Packers",
    "Houston Texans",
    "Indianapolis Colts",
    "Jacksonville Jaguars",
    "Kansas City Chiefs",
    "Las Vegas Raiders",
    "Los Angeles Chargers",
    "Los Angeles Rams",
    "Miami Dolphins",
    "Minnesota Vikings",
    "New England Patriots",
    "New Orleans Saints",
    "New York Giants",
    "New York Jets",
    "Philadelphia Eagles",
    "Pittsburgh Steelers",
    "San Francisco 49ers",
    "Seattle Seahawks",
    "Tampa Bay Buccaneers",
    "Tennessee Titans",
    "Washington Commanders",
]


NFL_DIVISIONS = {
    "AFC EAST": [
        "Buffalo Bills",
        "Miami Dolphins",
        "New England Patriots",
        "New York Jets",
    ],
    "AFC NORTH": [
        "Baltimore Ravens",
        "Cincinnati Bengals",
        "Cleveland Browns",
        "Pittsburgh Steelers",
    ],
    "AFC SOUTH": [
        "Houston Texans",
        "Indianapolis Colts",
        "Jacksonville Jaguars",
        "Tennessee Titans",
    ],
    "AFC WEST": [
        "Denver Broncos",
        "Kansas City Chiefs",
        "Las Vegas Raiders",
        "Los Angeles Chargers",
    ],
    "NFC EAST": [
        "Dallas Cowboys",
        "New York Giants",
        "Philadelphia Eagles",
        "Washington Commanders",
    ],
    "NFC NORTH": [
        "Chicago Bears",
        "Detroit Lions",
        "Green Bay Packers",
        "Minnesota Vikings",
    ],
    "NFC SOUTH": [
        "Atlanta Falcons",
        "Carolina Panthers",
        "New Orleans Saints",
        "Tampa Bay Buccaneers",
    ],
    "NFC WEST": [
        "Arizona Cardinals",
        "Los Angeles Rams",
        "San Francisco 49ers",
        "Seattle Seahawks",
    ],
}


NBA_TEAMS = [
    "Atlanta Hawks",
    "Boston Celtics",
    "Brooklyn Nets",
    "Charlotte Hornets",
    "Chicago Bulls",
    "Cleveland Cavaliers",
    "Dallas Mavericks",
    "Denver Nuggets",
    "Detroit Pistons",
    "Golden State Warriors",
    "Houston Rockets",
    "Indiana Pacers",
    "Los Angeles Clippers",
    "Los Angeles Lakers",
    "Memphis Grizzlies",
    "Miami Heat",
    "Milwaukee Bucks",
    "Minnesota Timberwolves",
    "New Orleans Pelicans",
    "New York Knicks",
    "Oklahoma City Thunder",
    "Orlando Magic",
    "Philadelphia 76ers",
    "Phoenix Suns",
    "Portland Trail Blazers",
    "Sacramento Kings",
    "San Antonio Spurs",
    "Toronto Raptors",
    "Utah Jazz",
    "Washington Wizards",
]


NBA_DIVISIONS = {
    "Eastern Conference": {
        "Atlantic": [
            "Boston Celtics",
            "Brooklyn Nets",
            "New York Knicks",
            "Philadelphia 76ers",
            "Toronto Raptors",
        ],
        "Central": [
            "Chicago Bulls",
            "Cleveland Cavaliers",
            "Detroit Pistons",
            "Indiana Pacers",
            "Milwaukee Bucks",
        ],
        "Southeast": [
            "Atlanta Hawks",
            "Charlotte Hornets",
            "Miami Heat",
            "Orlando Magic",
            "Washington Wizards",
        ],
    },
    "Western Conference": {
        "Northwest": [
            "Denver Nuggets",
            "Minnesota Timberwolves",
            "Oklahoma City Thunder",
            "Portland Trail Blazers",
            "Utah Jazz",
        ],
        "Pacific": [
            "Golden State Warriors",
            "Los Angeles Clippers",
            "Los Angeles Lakers",
            "Phoenix Suns",
            "Sacramento Kings",
        ],
        "Southwest": [
            "Dallas Mavericks",
            "Houston Rockets",
            "Memphis Grizzlies",
            "New Orleans Pelicans",
            "San Antonio Spurs",
        ],
    },
}


class PQTriviaApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("I Have a List — PQ Trivia Engine")
        if APP_ICON_FILE.exists():
            self.iconbitmap(str(APP_ICON_FILE))
        self.geometry("1280x720")
        self.minsize(1000, 650)
        self.resizable(True, True)

        self.is_fullscreen = False
        self.bind("<F11>", self.toggle_fullscreen)
        self.bind("<Escape>", self.exit_fullscreen)

        # Current quiz/game data
        self.category = ""
        self.game_mode = "ranked_list"
        self.recommended_players = 2

        self.number_of_answers = 0
        self.answers = []

        self.hint_sections = []
        self.hint_items = []
        self.hint_board_style = None
        self.selected_answer_index = None

        # Quiz-builder state
        self.builder_mode = ""
        self.builder_title = ""
        self.builder_recommended_players = 0
        self.builder_hints = []
        self.builder_hint_preset = "Custom Hints"
        self.builder_year_count = 0
        self.builder_include_current_year = True
        self.builder_answers_per_year = 1
        self.builder_answers = []
        self.builder_aliases = []
        self.builder_editing_quiz_id = None
        self.builder_editing_quiz_index = None
        self.builder_rows = []

        # Player/game state
        self.players = []
        self.player_count = 2
        self.player_name_entries = []
        self.player_color_menus = []
        self.current_player_index = 0
        self.guessed_by = {}
        self.history = []
        self.last_message = ""
        self.auto_end_when_clinched = False
        self.eliminate_when_out = False
        self.require_answer_selection = False
        self.fill_duplicates_bottom_up = False
        self.pick_spot_warning = False
        self.pending_guess_text = ""
        self.last_end_state = {
            "ended_early": False,
            "mathematically_over": False,
            "forfeit_ended": False,
        }

        self.available_colors = [
            "Red",
            "Blue",
            "Green",
            "Yellow",
            "Purple",
            "Cyan",
            "White",
            "Orange",
            "Pink",
            "Lime",
            "Gold",
            "Teal",
        ]

        self.color_map = {
            "Red": "#ff4d4d",
            "Blue": "#4da6ff",
            "Green": "#4dff88",
            "Yellow": "#ffff66",
            "Purple": "#cc66ff",
            "Cyan": "#66ffff",
            "White": "#ffffff",
            "Orange": "#ff9933",
            "Pink": "#ff66b3",
            "Lime": "#99ff66",
            "Gold": "#ffd24d",
            "Teal": "#4dd2b8",
        }

        # Image state/cache
        self.image_cache = {}
        self.missing_logo_warnings = set()
        self.main_menu_bg_source = None
        self.main_logo_source = None
        self.main_menu_bg_photo = None
        self.main_logo_photo = None
        self.main_menu_canvas = None

        # Shared background used by every non-main-menu screen.
        self.shared_bg_canvas = None
        self.shared_bg_photo = None
        self.shared_bg_darken = COLOR_SCREEN_SHADE
        self.shared_bg_title = None
        self.shared_bg_subtitle = None
        self.shared_bg_decorated_title = False

        self.quiz_bank = self.load_quiz_bank()
        self.show_main_menu()

    # -------------------------
    # BASIC HELPERS
    # -------------------------
    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

        # Do not leave stale widget references behind after changing screens.
        self.main_menu_canvas = None
        self.shared_bg_canvas = None

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.attributes("-fullscreen", False)

    def normalize(self, text):
        return " ".join(text.strip().lower().split())

    def accepted_answer_forms(self, answer, aliases=None):
        """Return every automatic form that should count as correct."""
        accepted_forms = set()
        answer_options = [answer] + list(aliases or [])

        for option in answer_options:
            normalized_option = self.normalize(option)
            if not normalized_option:
                continue

            accepted_forms.add(normalized_option)
            accepted_forms.add(normalized_option.split()[-1])

        return accepted_forms

    def answer_matches_guess(self, guess, answer, aliases=None):
        normalized_guess = self.normalize(guess)
        return normalized_guess in self.accepted_answer_forms(answer, aliases)

    def mode_display_name(self, mode):
        if mode == "ranked_list":
            return "Ranking Quiz"
        if mode == "hint_board":
            return "Hint Board Quiz"
        return "Quiz"

    def canonical_team_name(self, text, league):
        """Return the official team name for a typed NFL/NBA hint, or None."""
        normalized = self.normalize(text)
        teams = NFL_TEAMS if league == "nfl" else NBA_TEAMS
        for team_name in teams:
            if self.normalize(team_name) == normalized:
                return team_name
        return None

    # -------------------------
    # IMAGE HELPERS
    # -------------------------
    def team_name_to_filename(self, team_name):
        filename = team_name.lower().replace(" ", "_")
        return f"{filename}.png"

    def get_nba_logo(self, team_name, size=(42, 42)):
        filename = self.team_name_to_filename(team_name)
        logo_path = NBA_LOGO_DIRECTORY / filename

        if not logo_path.exists():
            if team_name not in self.missing_logo_warnings:
                print(f"Missing NBA logo: {team_name} -> {logo_path}")
                self.missing_logo_warnings.add(team_name)
            return None

        cache_key = (str(logo_path), size)

        if cache_key not in self.image_cache:
            try:
                image = Image.open(logo_path).convert("RGBA")
                self.image_cache[cache_key] = ctk.CTkImage(
                    light_image=image,
                    dark_image=image,
                    size=size,
                )
            except Exception as error:
                print(f"Could not load {logo_path.name}: {error}")
                return None

        return self.image_cache[cache_key]

    def _normalized_logo_stem(self, text):
        """Normalize team/logo text so filename differences do not matter."""
        return "".join(character for character in text.lower() if character.isalnum())

    def find_nfl_logo_path(self, team_name):
        """Find an NFL logo even if its filename is not exactly team_name.png."""
        if not NFL_LOGO_DIRECTORY.exists():
            warning_key = f"NFL_FOLDER::{NFL_LOGO_DIRECTORY}"
            if warning_key not in self.missing_logo_warnings:
                print(f"NFL logo folder not found: {NFL_LOGO_DIRECTORY}")
                self.missing_logo_warnings.add(warning_key)
            return None

        # Fast path: the filename convention used by the NBA assets.
        exact_path = NFL_LOGO_DIRECTORY / self.team_name_to_filename(team_name)
        if exact_path.exists():
            return exact_path

        team_key = self._normalized_logo_stem(team_name)
        supported_extensions = {".png", ".webp", ".jpg", ".jpeg"}
        candidates = []

        for path in NFL_LOGO_DIRECTORY.iterdir():
            if not path.is_file() or path.suffix.lower() not in supported_extensions:
                continue

            stem_key = self._normalized_logo_stem(path.stem)
            if stem_key == team_key:
                return path

            # Also allow names such as miami_dolphins_logo.png or
            # Jacksonville Jaguars Transparent.PNG.
            if team_key in stem_key:
                candidates.append(path)

        if candidates:
            return sorted(candidates, key=lambda path: (len(path.stem), path.name.lower()))[0]

        warning_key = f"NFL::{team_name}"
        if warning_key not in self.missing_logo_warnings:
            print(
                f"Missing NFL logo for {team_name}. "
                f"Looked in: {NFL_LOGO_DIRECTORY}"
            )
            self.missing_logo_warnings.add(warning_key)
        return None

    def get_nfl_logo(self, team_name, size=(50, 34)):
        """Load an NFL logo onto a transparent canvas without stretching it."""
        logo_path = self.find_nfl_logo_path(team_name)
        if logo_path is None:
            return None

        cache_key = ("nfl_logo", str(logo_path), size)
        if cache_key in self.image_cache:
            return self.image_cache[cache_key]

        try:
            image = Image.open(logo_path).convert("RGBA")

            alpha_box = image.getchannel("A").getbbox()
            if alpha_box:
                image = image.crop(alpha_box)

            # Build the backing bitmap at 4x display resolution.  The logo is
            # contained inside it, so wide/tall team marks keep their aspect ratio.
            scale = 4
            canvas_size = (max(size[0] * scale, 1), max(size[1] * scale, 1))
            max_logo_size = (
                int(canvas_size[0] * 0.92),
                int(canvas_size[1] * 0.90),
            )
            fitted = ImageOps.contain(
                image,
                max_logo_size,
                method=Image.Resampling.LANCZOS,
            )
            canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
            paste_x = (canvas_size[0] - fitted.width) // 2
            paste_y = (canvas_size[1] - fitted.height) // 2
            canvas.alpha_composite(fitted, (paste_x, paste_y))

            logo = ctk.CTkImage(
                light_image=canvas,
                dark_image=canvas,
                size=size,
            )
            self.image_cache[cache_key] = logo
            return logo
        except Exception as error:
            print(f"Could not load NFL logo {logo_path.name}: {error}")
            return None

    def get_menu_icon(self, image_path, size=(34, 34)):
        """Load, trim, and cache a transparent PNG icon for the main-menu buttons."""
        cache_key = ("menu_icon", str(image_path), size)

        if cache_key in self.image_cache:
            return self.image_cache[cache_key]

        if not image_path.exists():
            print(f"Missing menu icon: {image_path}")
            return None

        try:
            image = Image.open(image_path).convert("RGBA")

            # Remove transparent padding so the visible artwork fills
            # the requested icon size.
            alpha_box = image.getchannel("A").getbbox()
            if alpha_box:
                image = image.crop(alpha_box)

            icon = ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=size,
            )
            self.image_cache[cache_key] = icon
            return icon
        except Exception as error:
            print(f"Could not load menu icon {image_path.name}: {error}")
            return None

    def load_main_menu_assets(self):
        """Load the original menu artwork used by the Canvas main menu."""
        if MAIN_MENU_BG_FILE.exists():
            self.main_menu_bg_source = Image.open(MAIN_MENU_BG_FILE).convert("RGBA")
        else:
            self.main_menu_bg_source = None

        if MAIN_LOGO_FILE.exists():
            self.main_logo_source = Image.open(MAIN_LOGO_FILE).convert("RGBA")

            # Crop away transparent margins around the logo before scaling it.
            # This makes the visible logo genuinely larger rather than just
            # enlarging empty transparent space around it.
            alpha_box = self.main_logo_source.getchannel("A").getbbox()
            if alpha_box:
                self.main_logo_source = self.main_logo_source.crop(alpha_box)
        else:
            self.main_logo_source = None

    def get_brand_font(self, size, bold=True):
        """Return a clean bold font for PIL-rendered main-menu branding."""
        font_candidates = []

        if bold:
            font_candidates.extend(
                [
                    Path("C:/Windows/Fonts/arialbd.ttf"),
                    Path("C:/Windows/Fonts/Arial.ttf"),
                    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
                ]
            )
        else:
            font_candidates.extend(
                [
                    Path("C:/Windows/Fonts/arial.ttf"),
                    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
                ]
            )

        for font_path in font_candidates:
            try:
                if font_path.exists():
                    return ImageFont.truetype(str(font_path), size=size)
            except OSError:
                pass

        try:
            return ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size=size)
        except OSError:
            return ImageFont.load_default()

    def redraw_main_menu(self, event=None):
        """Redraw the full background/branding composition at the current size."""
        canvas = getattr(self, "main_menu_canvas", None)
        if canvas is None:
            return

        try:
            if not canvas.winfo_exists():
                return
        except tk.TclError:
            return

        width = canvas.winfo_width()
        height = canvas.winfo_height()

        if width <= 1 or height <= 1:
            return

        canvas.delete("artwork")

        # Build ONE PIL image containing the background, logo, subtitle and
        # footer. Keeping all four pieces in the same bitmap prevents the
        # raw Tk Canvas artwork from looking undersized next to DPI-scaled
        # CustomTkinter widgets.
        background_canvas = Image.new("RGBA", (width, height), COLOR_BG)

        if self.main_menu_bg_source is not None:
            fitted_background = ImageOps.contain(
                self.main_menu_bg_source,
                (width, height),
                method=Image.Resampling.LANCZOS,
            )
            bg_x = (width - fitted_background.width) // 2
            bg_y = (height - fitted_background.height) // 2
            background_canvas.alpha_composite(fitted_background, (bg_x, bg_y))

        # Much larger logo. Because it is composited directly into the same
        # bitmap as the background, its size is now truly relative to the
        # visible background instead of fighting Windows DPI scaling.
        if self.main_logo_source is not None:
            logo_width = int(width * 0.305)
            logo_ratio = self.main_logo_source.height / self.main_logo_source.width
            logo_height = int(logo_width * logo_ratio)

            resized_logo = self.main_logo_source.resize(
                (logo_width, logo_height),
                Image.Resampling.LANCZOS,
            )

            logo_x = (width - logo_width) // 2
            logo_center_y = int(height * 0.25)
            logo_y = logo_center_y - (logo_height // 2)

            background_canvas.alpha_composite(
                resized_logo,
                (logo_x, logo_y),
            )

        draw = ImageDraw.Draw(background_canvas)

        # Larger subtitle.
        subtitle_font = self.get_brand_font(
            max(24, int(height * 0.032)),
            bold=True,
        )
        subtitle = "SPORTS TRIVIA • BUILT YOUR WAY"
        subtitle_box = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        subtitle_width = subtitle_box[2] - subtitle_box[0]

        draw.text(
            (
                (width - subtitle_width) // 2,
                int(height * 0.49),
            ),
            subtitle,
            font=subtitle_font,
            fill="#c7d5ea",
        )

        # Footer stays genuinely near the bottom, leaving a large clean gap
        # between it and the now-shorter menu panel.
        footer_font = self.get_brand_font(
            max(11, int(height * 0.014)),
            bold=True,
        )
        footer = "Build quizzes • Challenge friends • Own the board"
        footer_box = draw.textbbox((0, 0), footer, font=footer_font)
        footer_width = footer_box[2] - footer_box[0]
        footer_height = footer_box[3] - footer_box[1]

        draw.text(
            (
                (width - footer_width) // 2,
                int(height * 0.970) - footer_height,
            ),
            footer,
            font=footer_font,
            fill=COLOR_FOOTER,
        )

        self.main_menu_bg_photo = ImageTk.PhotoImage(background_canvas)
        canvas.create_image(
            width // 2,
            height // 2,
            image=self.main_menu_bg_photo,
            anchor="center",
            tags="artwork",
        )


    def get_play_menu_title_font(self, size):
        """Use a condensed sports-style display font when one is available."""
        font_candidates = [
            Path("C:/Windows/Fonts/impact.ttf"),
            Path("C:/Windows/Fonts/arialbd.ttf"),
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        ]

        for font_path in font_candidates:
            try:
                if font_path.exists():
                    return ImageFont.truetype(str(font_path), size=size)
            except OSError:
                pass

        return self.get_brand_font(size, bold=True)

    def setup_shared_background(
        self,
        darken=COLOR_SCREEN_SHADE,
        title=None,
        subtitle=None,
        decorated_title=False,
    ):
        """
        Put the same sports-stadium artwork behind any screen in the game.

        The background is drawn on a full-window Canvas before the interactive
        widgets are created, so all normal panels/buttons sit above it.
        """
        self.configure(fg_color=COLOR_BG)
        self.load_main_menu_assets()

        self.shared_bg_darken = darken
        self.shared_bg_title = title
        self.shared_bg_subtitle = subtitle
        self.shared_bg_decorated_title = decorated_title

        self.shared_bg_canvas = tk.Canvas(
            self,
            highlightthickness=0,
            bd=0,
            bg=COLOR_BG,
        )
        self.shared_bg_canvas.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1,
        )
        self.shared_bg_canvas.bind(
            "<Configure>",
            self.redraw_shared_background,
        )

        # Draw once right away as well as on future resizes.
        self.after(10, self.redraw_shared_background)
        return self.shared_bg_canvas

    def redraw_shared_background(self, event=None):
        """Resize and redraw the shared background without cropping/zooming it."""
        canvas = getattr(self, "shared_bg_canvas", None)
        if canvas is None:
            return

        try:
            if not canvas.winfo_exists():
                return
        except tk.TclError:
            return

        width = canvas.winfo_width()
        height = canvas.winfo_height()
        if width <= 1 or height <= 1:
            return

        canvas.delete("shared_background")

        background_canvas = Image.new(
            "RGBA",
            (width, height),
            COLOR_BG,
        )

        if self.main_menu_bg_source is not None:
            fitted_background = ImageOps.contain(
                self.main_menu_bg_source,
                (width, height),
                method=Image.Resampling.LANCZOS,
            )
            bg_x = (width - fitted_background.width) // 2
            bg_y = (height - fitted_background.height) // 2
            background_canvas.alpha_composite(
                fitted_background,
                (bg_x, bg_y),
            )

        # A light dark overlay keeps text/cards readable while still leaving the
        # same stadium image clearly visible behind every screen.
        overlay_alpha = max(0, min(int(self.shared_bg_darken), 180))
        if overlay_alpha:
            shade = Image.new(
                "RGBA",
                (width, height),
                (1, 7, 18, overlay_alpha),
            )
            background_canvas = Image.alpha_composite(
                background_canvas,
                shade,
            )

        if self.shared_bg_title:
            self.draw_shared_screen_heading(
                background_canvas,
                self.shared_bg_title,
                self.shared_bg_subtitle,
                decorated=self.shared_bg_decorated_title,
            )

        self.shared_bg_photo = ImageTk.PhotoImage(background_canvas)
        canvas.create_image(
            width // 2,
            height // 2,
            image=self.shared_bg_photo,
            anchor="center",
            tags="shared_background",
        )

    def draw_shared_screen_heading(
        self,
        background_canvas,
        title,
        subtitle=None,
        decorated=False,
    ):
        """Draw a clean sports-broadcast header directly into the background."""
        width, height = background_canvas.size
        draw = ImageDraw.Draw(background_canvas)
        center_x = width // 2

        title_font = self.get_play_menu_title_font(
            max(38, int(height * 0.070))
        )
        title_text = str(title).upper()
        title_box = draw.textbbox((0, 0), title_text, font=title_font)
        title_width = title_box[2] - title_box[0]
        title_height = title_box[3] - title_box[1]
        title_x = center_x - title_width // 2
        title_y = int(height * 0.060)

        draw.text(
            (title_x + 3, title_y + 4),
            title_text,
            font=title_font,
            fill="#020713",
            stroke_width=2,
            stroke_fill="#020713",
        )
        draw.text(
            (title_x, title_y),
            title_text,
            font=title_font,
            fill="#f5f7fb",
            stroke_width=1,
            stroke_fill="#b9c5d6",
        )

        if decorated:
            # Crown and lightning only. The old floating 85 badge is intentionally
            # removed from this screen.
            crown_y = max(8, title_y - 30)
            crown_width = max(30, int(height * 0.044))
            crown_height = max(16, int(crown_width * 0.55))
            crown_half = crown_width // 2
            line_width = max(2, int(height * 0.003))

            crown_points = [
                (center_x - crown_half, crown_y + crown_height),
                (center_x - crown_half + 4, crown_y + 4),
                (center_x - crown_width // 5, crown_y + crown_height // 2),
                (center_x, crown_y),
                (center_x + crown_width // 5, crown_y + crown_height // 2),
                (center_x + crown_half - 4, crown_y + 4),
                (center_x + crown_half, crown_y + crown_height),
            ]
            draw.line(
                crown_points,
                fill=COLOR_GOLD,
                width=line_width,
                joint="curve",
            )
            draw.line(
                [
                    (center_x - crown_half, crown_y + crown_height),
                    (center_x + crown_half, crown_y + crown_height),
                ],
                fill=COLOR_GOLD,
                width=line_width,
            )

            def draw_bolt(cx, cy, mirrored=False):
                points = [
                    (-6, -22),
                    (8, -22),
                    (1, -5),
                    (13, -5),
                    (-8, 24),
                    (-1, 6),
                    (-13, 6),
                ]
                if mirrored:
                    points = [(-x, y) for x, y in points]
                draw.polygon(
                    [(cx + x, cy + y) for x, y in points],
                    fill="#215bd4",
                )

            bolt_y = title_y + title_height // 2 + 4
            draw_bolt(title_x - 38, bolt_y, mirrored=True)
            draw_bolt(title_x + title_width + 38, bolt_y)

        if subtitle:
            subtitle_text = str(subtitle).upper()
            subtitle_font = self.get_brand_font(
                max(15, int(height * 0.022)),
                bold=True,
            )
            subtitle_box = draw.textbbox(
                (0, 0),
                subtitle_text,
                font=subtitle_font,
            )
            subtitle_width = subtitle_box[2] - subtitle_box[0]
            subtitle_height = subtitle_box[3] - subtitle_box[1]
            subtitle_x = center_x - subtitle_width // 2
            subtitle_y = int(height * 0.165)

            draw.text(
                (subtitle_x, subtitle_y),
                subtitle_text,
                font=subtitle_font,
                fill="#dce4f2",
            )

            if decorated:
                x_offset = 28
                x_size = max(5, int(height * 0.009))
                x_line = max(2, int(height * 0.003))

                for x_center in [
                    subtitle_x - x_offset,
                    subtitle_x + subtitle_width + x_offset,
                ]:
                    y_center = subtitle_y + subtitle_height // 2
                    draw.line(
                        [
                            (x_center - x_size, y_center - x_size),
                            (x_center + x_size, y_center + x_size),
                        ],
                        fill=COLOR_GOLD,
                        width=x_line,
                    )
                    draw.line(
                        [
                            (x_center + x_size, y_center - x_size),
                            (x_center - x_size, y_center + x_size),
                        ],
                        fill=COLOR_GOLD,
                        width=x_line,
                    )

    def create_quiz_bank_card(self, parent, quiz):
        """Create one styled, clickable quiz-bank row."""
        mode = quiz.get("mode")

        card = ctk.CTkFrame(
            parent,
            height=78,
            fg_color=COLOR_QUIZ_CARD,
            corner_radius=11,
            border_width=1,
            border_color=COLOR_QUIZ_CARD_BORDER,
        )
        card.pack(fill="x", padx=9, pady=5)
        card.pack_propagate(False)

        # CustomTkinter requires width/height in the constructor. The older
        # accent.place(... height=-8) call was why the quiz bank rendered blank.
        accent = ctk.CTkFrame(
            card,
            width=4,
            height=68,
            fg_color=COLOR_QUIZ_CARD_ACCENT,
            corner_radius=4,
        )
        accent.place(x=0, rely=0.5, anchor="w")

        icon_box = ctk.CTkFrame(
            card,
            width=58,
            height=58,
            fg_color=COLOR_QUIZ_ICON_BG,
            corner_radius=8,
            border_width=1,
            border_color=COLOR_QUIZ_ICON_BORDER,
        )
        icon_box.pack(side="left", padx=(12, 12), pady=10)
        icon_box.pack_propagate(False)

        if mode == "ranked_list":
            quiz_icon = self.get_menu_icon(PLAY_ICON_FILE, size=(28, 28))
        else:
            quiz_icon = self.get_menu_icon(WHITE_CLIPBOARD_ICON_FILE, size=(28, 28))
            if quiz_icon is None:
                quiz_icon = self.get_menu_icon(BUILDER_ICON_FILE, size=(28, 28))

        icon_label = ctk.CTkLabel(icon_box, text="", image=quiz_icon)
        icon_label.place(relx=0.5, rely=0.5, anchor="center")

        pencil_icon = self.get_menu_icon(PENCIL_ICON_FILE, size=(20, 20))
        edit_button = ctk.CTkButton(
            card,
            text="EDIT QUIZ",
            image=pencil_icon,
            compound="left",
            font=("Arial", 13, "bold"),
            width=145,
            height=46,
            fg_color=COLOR_EDIT_BUTTON,
            hover_color=COLOR_EDIT_BUTTON_HOVER,
            text_color="#eef2fa",
            corner_radius=6,
            border_width=1,
            border_color=COLOR_EDIT_BORDER,
            command=lambda q=quiz: self.edit_quiz(q),
        )
        edit_button.pack(side="right", padx=(12, 14), pady=16)

        text_frame = ctk.CTkFrame(card, fg_color="transparent")
        text_frame.pack(side="left", fill="both", expand=True, pady=(11, 8))

        raw_title = quiz.get("title") or "Untitled Quiz"
        title_label = ctk.CTkLabel(
            text_frame,
            text=str(raw_title).upper(),
            font=("Arial", 17, "bold"),
            text_color="#f1f4fa",
            anchor="w",
            justify="left",
        )
        title_label.pack(anchor="w", fill="x")

        details_frame = ctk.CTkFrame(text_frame, fg_color="transparent")
        details_frame.pack(anchor="w", pady=(2, 0))

        mode_label = ctk.CTkLabel(
            details_frame,
            text=self.mode_display_name(mode),
            font=("Arial", 12, "bold"),
            text_color=COLOR_QUIZ_MODE,
        )
        mode_label.pack(side="left")

        bullet_label = ctk.CTkLabel(
            details_frame,
            text="  •  ",
            font=("Arial", 12),
            text_color=COLOR_QUIZ_DETAILS,
        )
        bullet_label.pack(side="left")

        recommendation_label = ctk.CTkLabel(
            details_frame,
            text=f"Recommended: {quiz.get('recommended_players', 2)} players",
            font=("Arial", 12),
            text_color=COLOR_QUIZ_DETAILS,
        )
        recommendation_label.pack(side="left")

        def open_quiz(event=None):
            self.load_quiz(quiz)

        for widget in [
            card,
            accent,
            icon_box,
            icon_label,
            text_frame,
            title_label,
            details_frame,
            mode_label,
            bullet_label,
            recommendation_label,
        ]:
            widget.bind("<Button-1>", open_quiz)
            try:
                widget.configure(cursor="hand2")
            except Exception:
                pass

    def load_quiz_bank(self):
        QUIZ_DIRECTORY.mkdir(parents=True, exist_ok=True)

        if not QUIZ_BANK_FILE.exists():
            QUIZ_BANK_FILE.write_text("[]", encoding="utf-8")
            return []

        try:
            data = json.loads(QUIZ_BANK_FILE.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
        except (json.JSONDecodeError, OSError):
            pass

        messagebox.showwarning(
            "Quiz Bank Error",
            "The quiz bank could not be read. A new empty quiz bank will be used.",
        )
        return []

    def save_quiz_bank(self):
        QUIZ_DIRECTORY.mkdir(parents=True, exist_ok=True)
        QUIZ_BANK_FILE.write_text(
            json.dumps(self.quiz_bank, indent=4),
            encoding="utf-8",
        )

    def add_quiz_to_bank(self, quiz):
        self.quiz_bank.append(quiz)
        self.save_quiz_bank()

    def update_quiz_in_bank(self, quiz):
        updated = False

        if self.builder_editing_quiz_id:
            for index, existing_quiz in enumerate(self.quiz_bank):
                if existing_quiz.get("id") == self.builder_editing_quiz_id:
                    self.quiz_bank[index] = quiz
                    updated = True
                    break

        if not updated and self.builder_editing_quiz_index is not None:
            if 0 <= self.builder_editing_quiz_index < len(self.quiz_bank):
                self.quiz_bank[self.builder_editing_quiz_index] = quiz
                updated = True

        if not updated:
            raise ValueError("The quiz being edited could not be found in the quiz bank.")

        self.save_quiz_bank()

    # -------------------------
    # MAIN MENU
    # -------------------------
    def show_main_menu(self):
        self.clear_screen()
        self.configure(fg_color=COLOR_BG)

        # Stadium artwork fills the entire app window. No extra PQ TRIVIA ENGINE
        # banner is drawn inside the game.
        self.main_menu_canvas = tk.Canvas(
            self,
            highlightthickness=0,
            bd=0,
            bg=COLOR_BG,
        )
        self.main_menu_canvas.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1,
        )

        self.load_main_menu_assets()
        self.main_menu_canvas.bind("<Configure>", self.redraw_main_menu)

        menu_panel = ctk.CTkFrame(
            self,
            width=435,
            height=224,
            fg_color=COLOR_PANEL,
            corner_radius=18,
            border_width=2,
            border_color="#50698f",
        )
        menu_panel.place(relx=0.5, rely=0.72, anchor="center")
        menu_panel.pack_propagate(False)

        play_icon = self.get_menu_icon(PLAY_ICON_FILE, size=(27, 27))
        builder_icon = self.get_menu_icon(BUILDER_ICON_FILE, size=(27, 27))
        exit_icon = self.get_menu_icon(EXIT_ICON_FILE, size=(24, 24))

        play_button = ctk.CTkButton(
            menu_panel,
            text="PLAY A QUIZ",
            image=play_icon,
            compound="left",
            font=("Arial", 20, "bold"),
            width=374,
            height=54,
            fg_color=COLOR_BLUE,
            hover_color=COLOR_BLUE_HOVER,
            text_color=COLOR_TEXT,
            corner_radius=13,
            border_width=2,
            border_color="#77a5ff",
            command=self.show_quiz_bank_menu,
        )
        play_button.pack(pady=(11, 7))

        builder_button = ctk.CTkButton(
            menu_panel,
            text="QUIZ BUILDER",
            image=builder_icon,
            compound="left",
            font=("Arial", 20, "bold"),
            width=374,
            height=54,
            fg_color=COLOR_GOLD,
            hover_color=COLOR_GOLD_HOVER,
            text_color="#111111",
            corner_radius=13,
            border_width=2,
            border_color="#ffe57b",
            command=self.show_quiz_builder_type_menu,
        )
        builder_button.pack()

        exit_button = ctk.CTkButton(
            menu_panel,
            text="EXIT",
            image=exit_icon,
            compound="left",
            font=("Arial", 18, "bold"),
            width=374,
            height=44,
            fg_color=COLOR_EXIT,
            hover_color=COLOR_EXIT_HOVER,
            text_color="#d6dbe3",
            corner_radius=13,
            border_width=2,
            border_color="#5a6d8c",
            command=self.destroy,
        )
        exit_button.pack(pady=(7, 0))

        menu_panel.lift()

    def show_quiz_bank_menu(self):
        self.clear_screen()
        self.quiz_bank = self.load_quiz_bank()

        self.setup_shared_background(
            darken=42,
            title="PLAY A QUIZ",
            subtitle="CHOOSE A QUIZ FROM YOUR QUIZ BANK.",
            decorated_title=True,
        )

        quiz_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=COLOR_QUIZ_BANK_PANEL,
            corner_radius=17,
            border_width=2,
            border_color="#29466f",
            scrollbar_fg_color=COLOR_QUIZ_BANK_PANEL,
            scrollbar_button_color="#4b5d78",
            scrollbar_button_hover_color="#697d9c",
        )
        quiz_frame.place(
            relx=0.5,
            rely=0.565,
            anchor="center",
            relwidth=0.68,
            relheight=0.59,
        )

        if not self.quiz_bank:
            empty_label = ctk.CTkLabel(
                quiz_frame,
                text=(
                    "YOUR QUIZ BANK IS EMPTY\n\n"
                    "Build your first quiz in Quiz Builder."
                ),
                font=("Arial", 18, "bold"),
                text_color=COLOR_QUIZ_DETAILS,
                justify="center",
            )
            empty_label.pack(pady=100)

        for quiz_number, quiz in enumerate(self.quiz_bank, start=1):
            try:
                self.create_quiz_bank_card(quiz_frame, quiz)
            except Exception as error:
                print(f"[PQ Trivia] Could not render quiz #{quiz_number}: {error}")
                error_row = ctk.CTkLabel(
                    quiz_frame,
                    text=f"QUIZ #{quiz_number} COULD NOT BE DISPLAYED — check terminal",
                    font=("Arial", 14, "bold"),
                    text_color="#ff8b8b",
                    fg_color="#30151b",
                    corner_radius=8,
                    height=44,
                )
                error_row.pack(fill="x", padx=10, pady=5)

        back_button = ctk.CTkButton(
            self,
            text="←   BACK TO MAIN MENU",
            font=("Arial", 16, "bold"),
            width=285,
            height=48,
            fg_color="#10224c",
            hover_color="#17336e",
            text_color="#f3f5fa",
            corner_radius=7,
            border_width=2,
            border_color="#3167d8",
            command=self.show_main_menu,
        )
        back_button.place(
            relx=0.5,
            rely=0.935,
            anchor="center",
        )

        quiz_frame.lift()
        back_button.lift()

    def load_quiz(self, quiz):
        self.category = quiz["title"]
        self.game_mode = quiz["mode"]
        self.recommended_players = quiz.get("recommended_players", 2)
        self.player_count = min(
            max(int(self.recommended_players), 1),
            len(self.available_colors),
        )

        self.answers = []
        self.hint_sections = []
        self.hint_items = []
        self.hint_board_style = None
        self.selected_answer_index = None
        self.auto_end_when_clinched = False
        self.eliminate_when_out = False
        self.require_answer_selection = self.game_mode == "hint_board"
        self.fill_duplicates_bottom_up = False
        self.pick_spot_warning = False
        self.pending_guess_text = ""

        if self.game_mode == "ranked_list":
            self.answers = list(quiz.get("answers", []))
            self.number_of_answers = len(self.answers)

        elif self.game_mode == "hint_board":
            self.hint_sections = list(quiz.get("sections", []))

            for section in self.hint_sections:
                for item in section.get("items", []):
                    self.hint_items.append(
                        {
                            "section": section.get("name", "Hints"),
                            "hint": item["hint"],
                            "answer": item["answer"],
                            "aliases": item.get("aliases", []),
                        }
                    )

            self.number_of_answers = len(self.hint_items)
            self.hint_board_style = self.detect_hint_board_style()
            print(
                f"[PQ Trivia] Loaded hint board style: {self.hint_board_style or 'standard'} "
                f"| section(s): {[section.get('name', '') for section in self.hint_sections]} "
                f"| hints: {len(self.hint_items)}"
            )

        self.show_player_count_screen()

    def edit_quiz(self, quiz):
        self.reset_builder()

        try:
            self.builder_editing_quiz_index = self.quiz_bank.index(quiz)
        except ValueError:
            self.builder_editing_quiz_index = None

        self.builder_editing_quiz_id = quiz.get("id")
        self.builder_mode = quiz.get("mode", "ranked_list")
        self.builder_title = quiz.get("title", "")
        self.builder_recommended_players = quiz.get("recommended_players", 2)

        if self.builder_mode == "ranked_list":
            self.builder_answers = list(quiz.get("answers", []))
            self.builder_aliases = [[] for _ in self.builder_answers]
            self.number_of_answers = len(self.builder_answers)

        else:
            sections = quiz.get("sections", [])
            if sections:
                self.builder_hint_preset = sections[0].get("name", "Custom Hints")

            for section in sections:
                for item in section.get("items", []):
                    self.builder_hints.append(item.get("hint", ""))
                    self.builder_answers.append(item.get("answer", ""))
                    self.builder_aliases.append(list(item.get("aliases", [])))

            self.number_of_answers = len(self.builder_answers)

        if self.number_of_answers <= 0:
            self.number_of_answers = 1
            self.builder_answers = [""]
            self.builder_aliases = [[]]
            if self.builder_mode == "hint_board":
                self.builder_hints = [""]

        self.show_quiz_builder_details()

    def reset_builder(self):
        self.builder_mode = ""
        self.builder_title = ""
        self.builder_recommended_players = 0
        self.builder_hints = []
        self.builder_hint_preset = "Custom Hints"
        self.builder_year_count = 0
        self.builder_include_current_year = True
        self.builder_answers_per_year = 1
        self.builder_answers = []
        self.builder_aliases = []
        self.builder_editing_quiz_id = None
        self.builder_editing_quiz_index = None
        self.builder_rows = []
        self.number_of_answers = 0

    def show_quiz_builder_type_menu(self):
        self.reset_builder()
        self.clear_screen()
        self.setup_shared_background(darken=64)

        title = ctk.CTkLabel(
            self,
            text="Quiz Builder",
            font=("Arial", 40, "bold"),
        )
        title.pack(pady=(55, 12))

        prompt = ctk.CTkLabel(
            self,
            text="What kind of quiz are you building?",
            font=("Arial", 21),
        )
        prompt.pack(pady=18)

        ranking_button = ctk.CTkButton(
            self,
            text="Ranking Quiz",
            font=("Arial", 22, "bold"),
            width=360,
            height=62,
            fg_color=COLOR_BLUE,
            hover_color=COLOR_BLUE_HOVER,
            border_width=2,
            border_color="#77a5ff",
            corner_radius=13,
            command=lambda: self.choose_builder_mode("ranked_list"),
        )
        ranking_button.pack(pady=15)

        ranking_note = ctk.CTkLabel(
            self,
            text="Players reveal an ordered list of answers.",
            font=("Arial", 15),
            text_color="#bbbbbb",
        )
        ranking_note.pack(pady=(0, 16))

        hint_button = ctk.CTkButton(
            self,
            text="Hint Board Quiz",
            font=("Arial", 22, "bold"),
            width=360,
            height=62,
            fg_color=COLOR_GOLD,
            hover_color=COLOR_GOLD_HOVER,
            text_color="#111111",
            border_width=2,
            border_color="#ffe57b",
            corner_radius=13,
            command=lambda: self.choose_builder_mode("hint_board"),
        )
        hint_button.pack(pady=15)

        hint_note = ctk.CTkLabel(
            self,
            text="Each answer is attached to a team, year, or custom hint.",
            font=("Arial", 15),
            text_color="#bbbbbb",
        )
        hint_note.pack(pady=(0, 20))

        back_button = ctk.CTkButton(
            self,
            text="Back",
            font=("Arial", 17),
            width=160,
            height=38,
            command=self.show_main_menu,
        )
        back_button.pack(pady=10)

    def choose_builder_mode(self, mode):
        self.builder_mode = mode
        self.show_quiz_builder_details()

    # -------------------------
    # QUIZ BUILDER: DETAILS
    # -------------------------
    def show_quiz_builder_details(self):
        self.clear_screen()
        self.setup_shared_background(darken=68)

        action_word = "Edit" if self.builder_editing_quiz_id or self.builder_editing_quiz_index is not None else "Build"

        title = ctk.CTkLabel(
            self,
            text=f"{action_word} a {self.mode_display_name(self.builder_mode)}",
            font=("Arial", 34, "bold"),
        )
        title.pack(pady=(40, 22))

        form_frame = ctk.CTkFrame(self, fg_color=COLOR_PANEL, border_width=1, border_color=COLOR_PANEL_BORDER, corner_radius=14)
        form_frame.pack(pady=10, padx=40)

        title_label = ctk.CTkLabel(
            form_frame,
            text="Quiz Title / Question",
            font=("Arial", 18, "bold"),
        )
        title_label.grid(row=0, column=0, padx=25, pady=(25, 8), sticky="w")

        self.builder_title_entry = ctk.CTkEntry(
            form_frame,
            width=600,
            height=44,
            font=("Arial", 16),
            placeholder_text="Example: Most Playoff Wins by an NFL Quarterback",
        )
        self.builder_title_entry.grid(row=1, column=0, padx=25, pady=(0, 18))
        self.builder_title_entry.insert(0, self.builder_title)

        answer_count_text = "Starting Number of Answers"
        if self.builder_mode == "hint_board":
            answer_count_text = "Starting Number of Hints (or Years for Years Past)"

        answer_count_label = ctk.CTkLabel(
            form_frame,
            text=answer_count_text,
            font=("Arial", 18, "bold"),
        )
        answer_count_label.grid(row=2, column=0, padx=25, pady=(8, 8), sticky="w")

        self.builder_answer_count_entry = ctk.CTkEntry(
            form_frame,
            width=180,
            height=42,
            font=("Arial", 16),
        )
        self.builder_answer_count_entry.grid(row=3, column=0, padx=25, pady=(0, 18), sticky="w")
        if self.number_of_answers:
            self.builder_answer_count_entry.insert(0, str(self.number_of_answers))

        recommended_label = ctk.CTkLabel(
            form_frame,
            text="Recommended Number of Players",
            font=("Arial", 18, "bold"),
        )
        recommended_label.grid(row=4, column=0, padx=25, pady=(8, 8), sticky="w")

        self.builder_recommended_entry = ctk.CTkEntry(
            form_frame,
            width=180,
            height=42,
            font=("Arial", 16),
        )
        self.builder_recommended_entry.grid(row=5, column=0, padx=25, pady=(0, 25), sticky="w")
        if self.builder_recommended_players:
            self.builder_recommended_entry.insert(
                0,
                str(self.builder_recommended_players),
            )

        continue_button = ctk.CTkButton(
            self,
            text="Continue",
            font=("Arial", 20),
            width=210,
            height=48,
            command=self.continue_from_builder_details,
        )
        continue_button.pack(pady=20)

        back_command = (
            self.show_quiz_bank_menu
            if self.builder_editing_quiz_id or self.builder_editing_quiz_index is not None
            else self.show_quiz_builder_type_menu
        )

        back_button = ctk.CTkButton(
            self,
            text="Back",
            font=("Arial", 16),
            width=150,
            height=36,
            command=back_command,
        )
        back_button.pack(pady=4)

    def continue_from_builder_details(self):
        title = self.builder_title_entry.get().strip()
        answer_count_text = self.builder_answer_count_entry.get().strip()
        recommended_text = self.builder_recommended_entry.get().strip()

        if not title:
            messagebox.showerror("Missing Title", "Please enter a quiz title or question.")
            return

        try:
            answer_count = int(answer_count_text)
            if answer_count <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Answer Count",
                "Number of answers must be a whole number greater than zero.",
            )
            return

        try:
            recommended_players = int(recommended_text)
            if not 1 <= recommended_players <= len(self.available_colors):
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Player Count",
                f"Recommended players must be between 1 and {len(self.available_colors)}.",
            )
            return

        self.builder_title = title
        self.number_of_answers = answer_count
        self.builder_recommended_players = recommended_players

        editing_existing = (
            self.builder_editing_quiz_id is not None
            or self.builder_editing_quiz_index is not None
        )

        if editing_existing:
            self.resize_builder_data(answer_count)
            self.show_builder_answer_entry_screen()
        elif self.builder_mode == "hint_board":
            self.show_hint_preset_menu()
        else:
            self.resize_builder_data(answer_count)
            self.show_builder_answer_entry_screen()

    def show_hint_preset_menu(self):
        self.clear_screen()
        self.setup_shared_background(darken=66)

        title = ctk.CTkLabel(
            self,
            text="Choose the Hint Board",
            font=("Arial", 34, "bold"),
        )
        title.pack(pady=(38, 10))

        subtitle = ctk.CTkLabel(
            self,
            text=self.builder_title,
            font=("Arial", 18),
        )
        subtitle.pack(pady=(0, 18))

        preset_label = ctk.CTkLabel(
            self,
            text="Hint Preset",
            font=("Arial", 19, "bold"),
        )
        preset_label.pack(pady=8)

        self.hint_preset_menu = ctk.CTkOptionMenu(
            self,
            values=["Custom Hints", "NFL Teams", "NBA Teams", "Years Past"],
            width=320,
            height=46,
            font=("Arial", 17),
            command=self.preview_hint_preset,
        )
        self.hint_preset_menu.pack(pady=8)
        self.hint_preset_menu.set(self.builder_hint_preset)

        self.hint_preset_note = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 16),
            text_color="#bbbbbb",
            wraplength=700,
        )
        self.hint_preset_note.pack(pady=12)

        self.preview_hint_preset(self.builder_hint_preset)

        ready_button = ctk.CTkButton(
            self,
            text="Ready to Fill In Answers",
            font=("Arial", 20),
            width=290,
            height=50,
            command=self.continue_from_hint_preset,
        )
        ready_button.pack(pady=25)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            font=("Arial", 16),
            width=150,
            height=36,
            command=self.show_quiz_builder_details,
        )
        back_button.pack(pady=4)

    def preview_hint_preset(self, preset_name):
        self.builder_hint_preset = preset_name

        if preset_name == "NFL Teams":
            note = (
                f"Uses {self.number_of_answers} NFL-team slots. Enter any NFL team "
                "using its full Location Team Name. Teams may be omitted or repeated."
            )
        elif preset_name == "NBA Teams":
            note = (
                f"Uses {self.number_of_answers} NBA-team slots. Enter any NBA team "
                "using its full Location Team Name. Teams may be omitted or repeated."
            )
        elif preset_name == "Years Past":
            year_count = self.builder_year_count or self.number_of_answers
            note = (
                f"Uses {year_count} years. Next, you will choose whether to include "
                "the current year and how many answers each year should have."
            )
        else:
            note = f"You will enter {self.number_of_answers} custom hints yourself."

        self.hint_preset_note.configure(text=note)

    def continue_from_hint_preset(self):
        preset_name = self.hint_preset_menu.get()
        self.builder_hint_preset = preset_name

        if preset_name in {"NFL Teams", "NBA Teams"}:
            # Preserve the number chosen on the quiz-details screen. Each slot is
            # editable, so the creator can omit teams or repeat the same team.
            self.builder_hints = [""] * self.number_of_answers
        elif preset_name == "Years Past":
            if not self.builder_year_count:
                self.builder_year_count = self.number_of_answers
            self.show_years_past_options()
            return
        else:
            self.builder_hints = [""] * self.number_of_answers

        self.builder_answers = [""] * self.number_of_answers
        self.builder_aliases = [[] for _ in range(self.number_of_answers)]
        self.show_builder_answer_entry_screen()

    def show_years_past_options(self):
        self.clear_screen()
        self.setup_shared_background(darken=68)

        current_year = datetime.now().year

        title = ctk.CTkLabel(
            self,
            text="Years Past Options",
            font=("Arial", 34, "bold"),
        )
        title.pack(pady=(42, 10))

        subtitle = ctk.CTkLabel(
            self,
            text=self.builder_title,
            font=("Arial", 18),
            wraplength=850,
        )
        subtitle.pack(pady=(0, 18))

        year_count_label = ctk.CTkLabel(
            self,
            text=f"Number of years: {self.builder_year_count}",
            font=("Arial", 18, "bold"),
        )
        year_count_label.pack(pady=10)

        options_frame = ctk.CTkFrame(self, fg_color=COLOR_PANEL, border_width=1, border_color=COLOR_PANEL_BORDER, corner_radius=14)
        options_frame.pack(pady=18, padx=40)

        include_label = ctk.CTkLabel(
            options_frame,
            text=f"Include {current_year}?",
            font=("Arial", 18, "bold"),
        )
        include_label.grid(row=0, column=0, padx=28, pady=(25, 8), sticky="w")

        self.include_current_year_menu = ctk.CTkOptionMenu(
            options_frame,
            values=["Yes", "No"],
            width=180,
            height=42,
            font=("Arial", 16),
        )
        self.include_current_year_menu.grid(
            row=1,
            column=0,
            padx=28,
            pady=(0, 22),
            sticky="w",
        )
        self.include_current_year_menu.set(
            "Yes" if self.builder_include_current_year else "No"
        )

        answers_per_year_label = ctk.CTkLabel(
            options_frame,
            text="Answers Per Year",
            font=("Arial", 18, "bold"),
        )
        answers_per_year_label.grid(
            row=2,
            column=0,
            padx=28,
            pady=(5, 8),
            sticky="w",
        )

        self.answers_per_year_entry = ctk.CTkEntry(
            options_frame,
            width=180,
            height=42,
            font=("Arial", 16),
            placeholder_text="1",
        )
        self.answers_per_year_entry.grid(
            row=3,
            column=0,
            padx=28,
            pady=(0, 25),
            sticky="w",
        )
        self.answers_per_year_entry.insert(
            0,
            str(self.builder_answers_per_year),
        )

        continue_button = ctk.CTkButton(
            self,
            text="Ready to Fill In Answers",
            font=("Arial", 20),
            width=290,
            height=50,
            command=self.continue_from_years_past_options,
        )
        continue_button.pack(pady=22)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            font=("Arial", 16),
            width=150,
            height=36,
            command=self.back_from_years_past_options,
        )
        back_button.pack(pady=4)

    def continue_from_years_past_options(self):
        answers_per_year_text = self.answers_per_year_entry.get().strip()

        try:
            answers_per_year = int(answers_per_year_text)
            if answers_per_year <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Answer Count",
                "Answers per year must be a whole number greater than zero.",
            )
            return

        self.builder_include_current_year = (
            self.include_current_year_menu.get() == "Yes"
        )
        self.builder_answers_per_year = answers_per_year

        current_year = datetime.now().year
        first_year = (
            current_year
            if self.builder_include_current_year
            else current_year - 1
        )

        years = [
            str(first_year - offset)
            for offset in range(self.builder_year_count)
        ]

        self.builder_hints = []
        for year in years:
            for answer_number in range(1, answers_per_year + 1):
                if answers_per_year == 1:
                    hint = year
                else:
                    hint = f"{year} — Answer {answer_number}"
                self.builder_hints.append(hint)

        self.number_of_answers = len(self.builder_hints)
        self.builder_answers = [""] * self.number_of_answers
        self.builder_aliases = [[] for _ in range(self.number_of_answers)]
        self.show_builder_answer_entry_screen()

    def back_from_years_past_options(self):
        self.number_of_answers = self.builder_year_count
        self.builder_hints = []
        self.show_hint_preset_menu()

    # -------------------------
    # QUIZ BUILDER: ANSWERS
    # -------------------------
    def show_builder_answer_entry_screen(self):
        self.clear_screen()
        self.setup_shared_background(darken=72)
        self.resize_builder_data(max(self.number_of_answers, 1))

        editing_existing = (
            self.builder_editing_quiz_id is not None
            or self.builder_editing_quiz_index is not None
        )

        title = ctk.CTkLabel(
            self,
            text="Edit the Quiz" if editing_existing else "Fill In the Quiz",
            font=("Arial", 34, "bold"),
        )
        title.pack(pady=(18, 5))

        category_label = ctk.CTkLabel(
            self,
            text=self.builder_title,
            font=("Arial", 18),
            wraplength=900,
        )
        category_label.pack(pady=4)

        instructions = ctk.CTkLabel(
            self,
            text="Add, remove, or change any answer before saving.",
            font=("Arial", 15),
            text_color="#bbbbbb",
        )
        instructions.pack(pady=4)

        self.builder_rows_container = ctk.CTkScrollableFrame(
            self,
            width=930,
            height=430,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=14,
        )
        self.builder_rows_container.pack(pady=10)

        self.builder_rows = []
        for index in range(self.number_of_answers):
            hint = self.builder_hints[index] if self.builder_mode == "hint_board" else ""
            answer = self.builder_answers[index]
            aliases = self.builder_aliases[index]
            self.create_builder_row(hint=hint, answer=answer, aliases=aliases)

        controls_frame = ctk.CTkFrame(self, fg_color="transparent")
        controls_frame.pack(pady=6)

        add_button = ctk.CTkButton(
            controls_frame,
            text="+ Add Answer",
            font=("Arial", 17, "bold"),
            width=170,
            height=42,
            fg_color="#2f7d32",
            hover_color="#3b9140",
            command=self.add_builder_row,
        )
        add_button.pack(side="left", padx=7)

        save_button = ctk.CTkButton(
            controls_frame,
            text="Save Quiz Changes" if editing_existing else "Save Quiz to Quiz Bank",
            font=("Arial", 18, "bold"),
            width=250,
            height=44,
            command=self.save_built_quiz,
        )
        save_button.pack(side="left", padx=7)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            font=("Arial", 16),
            width=150,
            height=35,
            command=self.back_from_builder_answer_entry,
        )
        back_button.pack(pady=4)

    def resize_builder_data(self, target_count):
        target_count = max(int(target_count), 1)

        self.builder_answers = (
            list(self.builder_answers[:target_count])
            + [""] * max(0, target_count - len(self.builder_answers))
        )
        self.builder_aliases = (
            list(self.builder_aliases[:target_count])
            + [[] for _ in range(max(0, target_count - len(self.builder_aliases)))]
        )

        if self.builder_mode == "hint_board":
            self.builder_hints = (
                list(self.builder_hints[:target_count])
                + [""] * max(0, target_count - len(self.builder_hints))
            )

        self.number_of_answers = target_count

    def create_builder_row(self, hint="", answer="", aliases=None):
        row_frame = ctk.CTkFrame(self.builder_rows_container)
        row_frame.pack(fill="x", pady=5, padx=8)

        number_label = ctk.CTkLabel(
            row_frame,
            text="",
            font=("Arial", 16),
            width=42,
        )
        number_label.pack(side="left", padx=(6, 4))

        hint_entry = None
        if self.builder_mode == "hint_board":
            hint_entry = ctk.CTkEntry(
                row_frame,
                width=300,
                height=36,
                font=("Arial", 15),
                placeholder_text="Hint",
            )
            hint_entry.pack(side="left", padx=5)
            hint_entry.insert(0, hint)
            answer_width = 340
        else:
            answer_width = 650

        answer_entry = ctk.CTkEntry(
            row_frame,
            width=answer_width,
            height=36,
            font=("Arial", 15),
            placeholder_text="Answer",
        )
        answer_entry.pack(side="left", padx=5)
        answer_entry.insert(0, answer)

        row_data = {
            "frame": row_frame,
            "number_label": number_label,
            "hint_entry": hint_entry,
            "answer_entry": answer_entry,
            "aliases": list(aliases or []),
        }

        remove_button = ctk.CTkButton(
            row_frame,
            text="Remove",
            font=("Arial", 14),
            width=90,
            height=34,
            fg_color="#8b0000",
            hover_color="#a00000",
            command=lambda row=row_data: self.remove_builder_row(row),
        )
        remove_button.pack(side="left", padx=6)

        self.builder_rows.append(row_data)
        self.renumber_builder_rows()

    def add_builder_row(self):
        self.create_builder_row()
        self.number_of_answers = len(self.builder_rows)

    def remove_builder_row(self, row_data):
        if len(self.builder_rows) <= 1:
            messagebox.showerror(
                "Cannot Remove Answer",
                "A quiz must contain at least one answer.",
            )
            return

        if row_data in self.builder_rows:
            self.builder_rows.remove(row_data)
            row_data["frame"].destroy()
            self.number_of_answers = len(self.builder_rows)
            self.renumber_builder_rows()

    def renumber_builder_rows(self):
        for index, row in enumerate(self.builder_rows, start=1):
            row["number_label"].configure(text=f"{index}.")

    def capture_builder_rows(self):
        self.builder_answers = []
        self.builder_hints = []
        self.builder_aliases = []

        for row in self.builder_rows:
            self.builder_answers.append(row["answer_entry"].get().strip())
            self.builder_aliases.append(list(row.get("aliases", [])))
            if self.builder_mode == "hint_board":
                self.builder_hints.append(row["hint_entry"].get().strip())

        self.number_of_answers = len(self.builder_rows)

    def back_from_builder_answer_entry(self):
        self.capture_builder_rows()

        if self.builder_editing_quiz_id is not None or self.builder_editing_quiz_index is not None:
            self.show_quiz_builder_details()
        elif self.builder_mode == "hint_board" and self.builder_hint_preset == "Years Past":
            self.show_years_past_options()
        elif self.builder_mode == "hint_board":
            self.show_hint_preset_menu()
        else:
            self.show_quiz_builder_details()

    def save_built_quiz(self):
        self.capture_builder_rows()

        if any(not answer for answer in self.builder_answers):
            messagebox.showerror(
                "Missing Answer",
                "Please fill in every answer before saving the quiz.",
            )
            return

        if self.builder_mode == "hint_board" and any(not hint for hint in self.builder_hints):
            messagebox.showerror(
                "Missing Hint",
                "Please fill in every hint before saving the quiz.",
            )
            return

        # Team presets accept any subset and repeats, but each typed hint must
        # match an official full team name so the correct logo can be found.
        if self.builder_mode == "hint_board" and self.builder_hint_preset in {"NFL Teams", "NBA Teams"}:
            league = "nfl" if self.builder_hint_preset == "NFL Teams" else "nba"
            canonical_hints = []
            invalid_hints = []

            for hint in self.builder_hints:
                canonical = self.canonical_team_name(hint, league)
                if canonical is None:
                    invalid_hints.append(hint)
                else:
                    canonical_hints.append(canonical)

            if invalid_hints:
                league_name = "NFL" if league == "nfl" else "NBA"
                messagebox.showerror(
                    "Invalid Team Hint",
                    (
                        f"Every {league_name} team hint must use the full team name.\n\n"
                        "These hints were not recognized:\n"
                        + "\n".join(f"• {hint}" for hint in invalid_hints)
                    ),
                )
                return

            self.builder_hints = canonical_hints

        editing_existing = (
            self.builder_editing_quiz_id is not None
            or self.builder_editing_quiz_index is not None
        )

        quiz_id = self.builder_editing_quiz_id or str(uuid.uuid4())
        quiz = {
            "id": quiz_id,
            "title": self.builder_title,
            "mode": self.builder_mode,
            "recommended_players": self.builder_recommended_players,
        }

        if self.builder_mode == "ranked_list":
            quiz["answers"] = list(self.builder_answers)
        else:
            quiz["sections"] = [
                {
                    "name": self.builder_hint_preset or "Custom Hints",
                    "items": [
                        {
                            "hint": hint,
                            "answer": answer,
                            "aliases": aliases,
                        }
                        for hint, answer, aliases in zip(
                            self.builder_hints,
                            self.builder_answers,
                            self.builder_aliases,
                        )
                    ],
                }
            ]

        try:
            if editing_existing:
                self.update_quiz_in_bank(quiz)
            else:
                self.add_quiz_to_bank(quiz)
        except (OSError, ValueError) as error:
            messagebox.showerror(
                "Save Failed",
                f"The quiz could not be saved.\n\n{error}",
            )
            return

        messagebox.showinfo(
            "Quiz Updated" if editing_existing else "Quiz Saved",
            (
                f"{self.builder_title} was updated."
                if editing_existing
                else f"{self.builder_title} was added to your quiz bank."
            ),
        )
        self.show_quiz_bank_menu()

    def show_player_count_screen(self):
        self.clear_screen()
        self.setup_shared_background(darken=68)

        title = ctk.CTkLabel(
            self,
            text="Quiz Setup",
            font=("Arial", 34, "bold"),
        )
        title.pack(pady=(22, 6))

        subtitle = ctk.CTkLabel(
            self,
            text=f"Quiz: {self.category}",
            font=("Arial", 17),
            wraplength=900,
        )
        subtitle.pack(pady=3)

        recommended_label = ctk.CTkLabel(
            self,
            text=f"Recommended players: {self.recommended_players}",
            font=("Arial", 15),
            text_color="#bbbbbb",
        )
        recommended_label.pack(pady=(2, 8))

        setup_frame = ctk.CTkScrollableFrame(
            self,
            width=720,
            height=435,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=14,
        )
        setup_frame.pack(pady=6, padx=30)

        count_label = ctk.CTkLabel(
            setup_frame,
            text="Number of Players",
            font=("Arial", 20, "bold"),
        )
        count_label.pack(pady=(18, 8))

        maximum_players = len(self.available_colors)
        default_count = min(max(int(self.recommended_players), 1), maximum_players)

        self.player_count_menu = ctk.CTkOptionMenu(
            setup_frame,
            values=[str(number) for number in range(1, maximum_players + 1)],
            width=220,
            height=44,
            font=("Arial", 18),
        )
        self.player_count_menu.pack(pady=(0, 16))
        self.player_count_menu.set(
            str(getattr(self, "player_count", default_count) or default_count)
        )

        rules_label = ctk.CTkLabel(
            setup_frame,
            text="Game Rules",
            font=("Arial", 20, "bold"),
        )
        rules_label.pack(pady=(8, 6))

        self.require_selection_switch = ctk.CTkSwitch(
            setup_frame,
            text="Require selecting the answer slot before guessing",
            font=("Arial", 16),
            width=580,
        )
        self.require_selection_switch.pack(padx=30, pady=7, anchor="w")
        if self.require_answer_selection:
            self.require_selection_switch.select()

        self.duplicate_order_switch = ctk.CTkSwitch(
            setup_frame,
            text="Fill duplicate answers from bottom to top",
            font=("Arial", 16),
            width=580,
        )
        self.duplicate_order_switch.pack(padx=30, pady=7, anchor="w")
        if self.fill_duplicates_bottom_up:
            self.duplicate_order_switch.select()

        duplicate_note = ctk.CTkLabel(
            setup_frame,
            text=(
                "When this is off, duplicate answers fill from top to bottom. "
                "This only matters when answer selection is not required."
            ),
            font=("Arial", 13),
            text_color="#999999",
            wraplength=610,
            justify="left",
        )
        duplicate_note.pack(padx=48, pady=(0, 8), anchor="w")

        self.auto_end_switch = ctk.CTkSwitch(
            setup_frame,
            text="End the quiz when a winner has mathematically clinched",
            font=("Arial", 16),
            width=580,
        )
        self.auto_end_switch.pack(padx=30, pady=7, anchor="w")
        if self.auto_end_when_clinched:
            self.auto_end_switch.select()

        self.eliminate_switch = ctk.CTkSwitch(
            setup_frame,
            text="Eliminate players who can no longer win or tie",
            font=("Arial", 16),
            width=580,
        )
        self.eliminate_switch.pack(padx=30, pady=(7, 20), anchor="w")
        if self.eliminate_when_out:
            self.eliminate_switch.select()

        continue_button = ctk.CTkButton(
            self,
            text="Continue to Player Names",
            font=("Arial", 20),
            width=280,
            height=48,
            command=self.continue_from_player_count,
        )
        continue_button.pack(pady=10)

        back_button = ctk.CTkButton(
            self,
            text="Back to Quiz Bank",
            font=("Arial", 16),
            width=190,
            height=34,
            command=self.show_quiz_bank_menu,
        )
        back_button.pack(pady=3)

    def continue_from_player_count(self):
        self.player_count = int(self.player_count_menu.get())
        self.require_answer_selection = bool(self.require_selection_switch.get())
        self.fill_duplicates_bottom_up = bool(self.duplicate_order_switch.get())
        self.auto_end_when_clinched = bool(self.auto_end_switch.get())
        self.eliminate_when_out = bool(self.eliminate_switch.get())
        self.show_player_setup_screen()

    def show_player_setup_screen(self):
        self.clear_screen()
        self.setup_shared_background(darken=68)

        title = ctk.CTkLabel(
            self,
            text="Player Setup",
            font=("Arial", 34, "bold"),
        )
        title.pack(pady=(24, 7))

        subtitle = ctk.CTkLabel(
            self,
            text=f"Quiz: {self.category}",
            font=("Arial", 16),
            wraplength=900,
        )
        subtitle.pack(pady=4)

        count_note = ctk.CTkLabel(
            self,
            text=f"Setting up {self.player_count} player{'s' if self.player_count != 1 else ''}",
            font=("Arial", 15),
            text_color="#bbbbbb",
        )
        count_note.pack(pady=(0, 10))

        player_frame = ctk.CTkScrollableFrame(
            self,
            width=820,
            height=445,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=14,
        )
        player_frame.pack(pady=8)

        self.player_name_entries = []
        self.player_color_menus = []

        for index in range(self.player_count):
            row = ctk.CTkFrame(player_frame)
            row.pack(fill="x", padx=12, pady=7)

            player_label = ctk.CTkLabel(
                row,
                text=f"Player {index + 1}",
                font=("Arial", 18, "bold"),
                width=115,
                anchor="w",
            )
            player_label.pack(side="left", padx=(14, 8), pady=12)

            name_entry = ctk.CTkEntry(
                row,
                width=390,
                height=40,
                font=("Arial", 16),
                placeholder_text=f"Player {index + 1} name",
            )
            name_entry.pack(side="left", padx=8, pady=12)
            self.player_name_entries.append(name_entry)

            color_menu = ctk.CTkOptionMenu(
                row,
                values=self.available_colors,
                width=180,
                height=40,
                font=("Arial", 16),
            )
            color_menu.pack(side="left", padx=8, pady=12)
            color_menu.set(self.available_colors[index])
            self.player_color_menus.append(color_menu)

        continue_button = ctk.CTkButton(
            self,
            text="Start Game",
            font=("Arial", 20),
            width=210,
            height=48,
            command=self.continue_from_player_setup,
        )
        continue_button.pack(pady=10)

        back_button = ctk.CTkButton(
            self,
            text="Change Player Count",
            font=("Arial", 16),
            width=200,
            height=35,
            command=self.show_player_count_screen,
        )
        back_button.pack(pady=4)

    def continue_from_player_setup(self):
        player_names = [entry.get().strip() for entry in self.player_name_entries]
        player_colors = [menu.get() for menu in self.player_color_menus]

        if any(not name for name in player_names):
            messagebox.showerror(
                "Missing Players",
                "Please enter a name for every player.",
            )
            return

        if len(set(player_colors)) != len(player_colors):
            messagebox.showerror(
                "Duplicate Colors",
                "Every player must choose a different color.",
            )
            return

        self.players = [
            {
                "name": name,
                "color": color,
                "score": 0,
                "strikes": 0,
                "eliminated": False,
                "forfeited": False,
            }
            for name, color in zip(player_names, player_colors)
        ]

        self.start_game()

    def start_game(self):
        self.current_player_index = 0
        self.guessed_by = {}
        self.history = []
        self.last_message = "Game started."
        self.selected_answer_index = None
        self.pick_spot_warning = False
        self.pending_guess_text = ""

        for player in self.players:
            player["eliminated"] = False
            player["forfeited"] = False

        self.show_game_board()

    def submit_guess(self):
        guess = self.guess_entry.get().strip()
        normalized_guess = self.normalize(guess)

        if not normalized_guess:
            self.guess_entry.delete(0, "end")
            self.last_message = "Blank guesses do not count."
            self.show_game_board()
            return

        # Keep utility commands available even when slot selection is required.
        if normalized_guess == "exit":
            self.guess_entry.delete(0, "end")
            self.pending_guess_text = ""
            self.pick_spot_warning = False
            self.end_game(ended_early=True)
            return

        if normalized_guess == "undo":
            self.guess_entry.delete(0, "end")
            self.pending_guess_text = ""
            self.pick_spot_warning = False
            self.undo_last_guess()
            return

        # This is intentionally checked BEFORE the answer is processed.
        # The guess is preserved so the player can pick a spot and submit
        # again without retyping it, and the turn never advances.
        if self.require_answer_selection and self.selected_answer_index is None:
            self.pick_spot_warning = True
            self.pending_guess_text = guess
            self.last_message = "Your guess was not submitted."
            self.show_game_board()
            return

        self.pick_spot_warning = False
        self.pending_guess_text = ""
        self.guess_entry.delete(0, "end")

        if self.game_mode == "ranked_list":
            self.handle_ranked_list_guess(guess, normalized_guess)

        elif self.game_mode == "hint_board":
            self.handle_hint_board_guess(guess)

    def total_quiz_answers(self):
        return len(self.answers) if self.game_mode == "ranked_list" else len(self.hint_items)

    def remaining_answer_count(self):
        return max(self.total_quiz_answers() - len(self.guessed_by), 0)

    def get_answer_data(self, slot_index):
        if self.game_mode == "ranked_list":
            return {
                "answer": self.answers[slot_index],
                "aliases": [],
                "label": f"Answer #{slot_index + 1}",
            }

        item = self.hint_items[slot_index]
        return {
            "answer": item["answer"],
            "aliases": item.get("aliases", []),
            "label": item["hint"],
        }

    def matching_answer_indices(self, guess, unanswered_only=False):
        matches = []

        for slot_index in range(self.total_quiz_answers()):
            if unanswered_only and slot_index in self.guessed_by:
                continue

            answer_data = self.get_answer_data(slot_index)
            if self.answer_matches_guess(
                guess,
                answer_data["answer"],
                answer_data["aliases"],
            ):
                matches.append(slot_index)

        if self.fill_duplicates_bottom_up:
            matches.reverse()

        return matches

    def non_forfeited_player_indices(self):
        return [
            index
            for index, player in enumerate(self.players)
            if not player.get("forfeited", False)
        ]

    def active_turn_player_indices(self):
        return [
            index
            for index, player in enumerate(self.players)
            if not player.get("forfeited", False)
            and not player.get("eliminated", False)
        ]

    def forfeit_player(self, player_index):
        if not (0 <= player_index < len(self.players)):
            return

        player = self.players[player_index]
        if player.get("forfeited", False):
            return

        confirmed = messagebox.askyesno(
            "Confirm Forfeit",
            (
                f"Should {player['name']} forfeit this quiz?\n\n"
                "A forfeit cannot be undone."
            ),
        )
        if not confirmed:
            return

        was_current_player = player_index == self.current_player_index
        player["forfeited"] = True
        player["eliminated"] = True
        self.selected_answer_index = None
        self.pick_spot_warning = False
        self.pending_guess_text = ""
        self.last_message = f"{player['name']} forfeited the quiz."

        remaining_players = self.non_forfeited_player_indices()
        if len(remaining_players) <= 1:
            self.end_game(forfeit_ended=True)
            return

        if was_current_player:
            self.switch_turn()

        if self.evaluate_mathematical_game_state():
            return

        if self.players[self.current_player_index].get("eliminated", False):
            self.switch_turn()

        self.show_game_board()

    def forfeit_current_player(self):
        """Forfeit only the player whose turn it currently is."""
        if not self.players:
            return
        self.forfeit_player(self.current_player_index)

    def game_is_mathematically_over(self):
        eligible_players = [
            player
            for player in self.players
            if not player.get("forfeited", False)
        ]

        if len(eligible_players) < 2:
            return False

        remaining = self.remaining_answer_count()
        highest_score = max(player["score"] for player in eligible_players)
        leaders = [
            player
            for player in eligible_players
            if player["score"] == highest_score
        ]

        if len(leaders) != 1:
            return False

        leader = leaders[0]
        return all(
            player is leader or leader["score"] > player["score"] + remaining
            for player in eligible_players
        )

    def update_mathematical_eliminations(self):
        previously_eliminated = {
            index: player.get("eliminated", False)
            for index, player in enumerate(self.players)
        }

        for player in self.players:
            player["eliminated"] = player.get("forfeited", False)

        eligible_players = [
            player
            for player in self.players
            if not player.get("forfeited", False)
        ]

        if not self.eliminate_when_out or len(eligible_players) < 2:
            return []

        remaining = self.remaining_answer_count()
        highest_score = max(player["score"] for player in eligible_players)
        newly_eliminated = []

        for index, player in enumerate(self.players):
            if player.get("forfeited", False):
                continue

            if player["score"] + remaining < highest_score:
                player["eliminated"] = True
                if not previously_eliminated.get(index, False):
                    newly_eliminated.append(player["name"])

        return newly_eliminated

    def evaluate_mathematical_game_state(self):
        newly_eliminated = self.update_mathematical_eliminations()

        if self.auto_end_when_clinched and self.game_is_mathematically_over():
            self.end_game(ended_early=False, mathematically_over=True)
            return True

        if newly_eliminated:
            eliminated_text = ", ".join(newly_eliminated)
            self.last_message += f" Eliminated: {eliminated_text}."

        return False

    def handle_ranked_list_guess(self, guess, normalized_guess):
        current_player = self.players[self.current_player_index]

        if self.require_answer_selection:
            if self.selected_answer_index is None:
                self.pick_spot_warning = True
                self.last_message = "Your guess was not submitted."
                self.show_game_board()
                return

            slot_index = self.selected_answer_index
            if slot_index in self.guessed_by:
                self.last_message = "That answer has already been filled. Select another one."
                self.selected_answer_index = None
                self.show_game_board()
                return

            answer_data = self.get_answer_data(slot_index)
            if not self.answer_matches_guess(
                guess,
                answer_data["answer"],
                answer_data["aliases"],
            ):
                self.selected_answer_index = None
                self.give_wrong_answer(guess)
                return
        else:
            unanswered_matches = self.matching_answer_indices(
                guess,
                unanswered_only=True,
            )

            if not unanswered_matches:
                # Repeating an answer that has already been filled is simply
                # a normal wrong guess. There is no separate "already said"
                # warning/retry mechanic anymore.
                self.give_wrong_answer(guess)
                return

            slot_index = unanswered_matches[0]
            answer_data = self.get_answer_data(slot_index)

        display_answer = answer_data["answer"]
        current_player["score"] += 1
        self.guessed_by[slot_index] = self.current_player_index

        self.history.append(
            {
                "mode": "ranked_list",
                "type": "correct",
                "player_index": self.current_player_index,
                "slot_index": slot_index,
                "display_answer": display_answer,
                "points": 1,
            }
        )

        self.last_message = (
            f"Correct! {current_player['name']} revealed {display_answer}."
        )
        self.selected_answer_index = None

        if len(self.guessed_by) == len(self.answers):
            self.end_game(ended_early=False)
            return

        if self.evaluate_mathematical_game_state():
            return

        self.switch_turn()
        self.show_game_board()

    def is_correct_for_hint_item(self, guess, item):
        return self.answer_matches_guess(
            guess,
            item["answer"],
            item.get("aliases", []),
        )

    def handle_hint_board_guess(self, guess):
        current_player = self.players[self.current_player_index]

        if self.require_answer_selection:
            if self.selected_answer_index is None:
                self.pick_spot_warning = True
                self.last_message = "Your guess was not submitted."
                self.show_game_board()
                return

            slot_index = self.selected_answer_index
            if slot_index in self.guessed_by:
                self.last_message = "That hint has already been answered. Select another one."
                self.selected_answer_index = None
                self.show_game_board()
                return

            answer_data = self.get_answer_data(slot_index)
            if not self.answer_matches_guess(
                guess,
                answer_data["answer"],
                answer_data["aliases"],
            ):
                self.selected_answer_index = None
                self.give_wrong_answer(guess)
                return
        else:
            unanswered_matches = self.matching_answer_indices(
                guess,
                unanswered_only=True,
            )

            if not unanswered_matches:
                # Repeating an answer that has already been filled is simply
                # a normal wrong guess. There is no separate "already said"
                # warning/retry mechanic anymore.
                self.give_wrong_answer(guess)
                return

            slot_index = unanswered_matches[0]
            answer_data = self.get_answer_data(slot_index)

        selected_item = self.hint_items[slot_index]
        current_player["score"] += 1
        self.guessed_by[slot_index] = self.current_player_index

        self.history.append(
            {
                "mode": "hint_board",
                "type": "correct",
                "player_index": self.current_player_index,
                "slot_index": slot_index,
                "hint": selected_item["hint"],
                "display_answer": selected_item["answer"],
                "points": 1,
            }
        )

        self.last_message = (
            f"Correct! {current_player['name']} revealed "
            f"{selected_item['hint']}: {selected_item['answer']}."
        )
        self.selected_answer_index = None

        if len(self.guessed_by) == len(self.hint_items):
            self.end_game(ended_early=False)
            return

        if self.evaluate_mathematical_game_state():
            return

        self.switch_turn()
        self.show_game_board()

    def give_wrong_answer(self, guess):
        current_player = self.players[self.current_player_index]
        current_player["strikes"] += 1

        self.history.append(
            {
                "mode": self.game_mode,
                "type": "wrong",
                "player_index": self.current_player_index,
                "guess": guess,
            }
        )

        self.last_message = f"Wrong. {current_player['name']} gets an X."

        self.switch_turn()
        self.show_game_board()

    def switch_turn(self):
        active_indices = self.active_turn_player_indices()
        if not active_indices:
            return

        if self.current_player_index not in active_indices:
            self.current_player_index = active_indices[0]
            return

        current_position = active_indices.index(self.current_player_index)
        self.current_player_index = active_indices[
            (current_position + 1) % len(active_indices)
        ]

    def select_answer_item(self, index):
        if not self.require_answer_selection:
            return

        if index in self.guessed_by:
            self.last_message = "That answer has already been filled. Pick another spot."
            self.selected_answer_index = None
            self.pick_spot_warning = bool(self.pending_guess_text)
        else:
            self.selected_answer_index = index
            self.pick_spot_warning = False
            answer_data = self.get_answer_data(index)
            self.last_message = f"Selected: {answer_data['label']}"

        self.show_game_board()

    def undo_last_guess(self):
        if not self.history:
            self.last_message = "Nothing to undo."
            self.pick_spot_warning = False
            self.pending_guess_text = ""
            self.show_game_board()
            return

        last_action = self.history.pop()
        player_index = last_action["player_index"]
        player = self.players[player_index]

        if last_action["type"] == "correct":
            slot_index = last_action["slot_index"]
            if slot_index in self.guessed_by:
                del self.guessed_by[slot_index]

            player["score"] -= last_action["points"]
            self.last_message = f"Undid correct guess: {last_action['display_answer']}."

        elif last_action["type"] == "wrong":
            player["strikes"] -= 1
            self.last_message = f"Undid wrong guess: {last_action['guess']}."

        self.update_mathematical_eliminations()
        self.current_player_index = player_index
        if self.players[self.current_player_index].get("eliminated", False):
            self.switch_turn()
        self.selected_answer_index = None
        self.pick_spot_warning = False
        self.pending_guess_text = ""

        self.show_game_board()

    def detect_hint_board_style(self):
        """Return 'nfl', 'nba', or None from the quiz data loaded in memory."""
        section_names = [
            self.normalize(section.get("name", ""))
            for section in self.hint_sections
        ]

        if "nfl teams" in section_names:
            return "nfl"
        if "nba teams" in section_names:
            return "nba"

        hint_names = {
            self.normalize(item.get("hint", ""))
            for item in self.hint_items
        }
        nfl_names = {self.normalize(team) for team in NFL_TEAMS}
        nba_names = {self.normalize(team) for team in NBA_TEAMS}

        if len(hint_names & nfl_names) >= 24:
            return "nfl"
        if len(hint_names & nba_names) >= 22:
            return "nba"
        return None

    # -------------------------
    # GAME BOARD UI
    # -------------------------
    def show_game_board(self):
        self.clear_screen()
        self.setup_shared_background(darken=78)

        top_frame = ctk.CTkFrame(self, fg_color=COLOR_PANEL, border_width=1, border_color=COLOR_PANEL_BORDER, corner_radius=14)
        top_frame.pack(fill="x", padx=20, pady=(10, 6))

        category_label = ctk.CTkLabel(
            top_frame,
            text=self.category,
            font=("Arial", 25, "bold"),
            wraplength=1000,
        )
        category_label.pack(pady=(7, 4))

        # Large, persistent warning for selection-required quizzes.
        # It remains until the player chooses a valid spot.
        if self.pick_spot_warning:
            warning_label = ctk.CTkLabel(
                top_frame,
                text="Pick a spot before answering",
                font=("Arial", 30, "bold"),
                text_color="#ffffff",
                fg_color=COLOR_WARNING,
                corner_radius=10,
                height=56,
            )
            warning_label.pack(fill="x", padx=30, pady=(4, 8))

        total_answers = self.total_quiz_answers()

        found_label = ctk.CTkLabel(
            top_frame,
            text=f"Answers Found: {len(self.guessed_by)}/{total_answers}",
            font=("Arial", 16),
        )
        found_label.pack(pady=2)

        enabled_rules = [
            "Selection required"
            if self.require_answer_selection
            else "Selection not required",
        ]
        if not self.require_answer_selection:
            duplicate_direction = (
                "bottom to top"
                if self.fill_duplicates_bottom_up
                else "top to bottom"
            )
            enabled_rules.append(f"Duplicates: {duplicate_direction}")
        if self.auto_end_when_clinched:
            enabled_rules.append("Auto-end when clinched")
        if self.eliminate_when_out:
            enabled_rules.append("Mathematical elimination")

        rules_label = ctk.CTkLabel(
            top_frame,
            text="Rules: " + " • ".join(enabled_rules),
            font=("Arial", 13),
            text_color="#999999",
            wraplength=1000,
        )
        rules_label.pack(pady=2)

        message_label = ctk.CTkLabel(
            top_frame,
            text=self.last_message,
            font=("Arial", 16),
            text_color="#dddddd",
        )
        message_label.pack(pady=(2, 5))

        middle_frame = ctk.CTkFrame(self, fg_color=COLOR_PANEL, border_width=1, border_color=COLOR_PANEL_BORDER, corner_radius=14)
        middle_frame.pack(fill="both", expand=True, padx=20, pady=6)

        self.build_scoreboard_panel(middle_frame)

        if self.game_mode == "ranked_list":
            self.build_ranked_list_board(middle_frame)
        elif self.game_mode == "hint_board":
            # Route special logo boards directly from the section name that is
            # currently in memory. This intentionally does NOT depend on any
            # previously stored detection flag. If the generic board can display
            # the heading "NFL Teams", this exact check will see the same text
            # and route to the NFL logo grid.
            live_section_names = [
                self.normalize(section.get("name", ""))
                for section in self.hint_sections
            ]

            if "nfl teams" in live_section_names:
                print(
                    f"[PQ Trivia NFL GRID V3] DIRECT NFL ROUTE | "
                    f"file={Path(__file__).resolve()} | sections={live_section_names}"
                )
                self.build_nfl_hint_board(middle_frame)
            elif "nba teams" in live_section_names:
                self.build_nba_hint_board(middle_frame)
            else:
                # Secondary safety net for older/custom-saved quizzes whose
                # section label may have changed but whose hints are still teams.
                detected_style = self.detect_hint_board_style()
                if detected_style == "nfl":
                    print(
                        f"[PQ Trivia NFL GRID V3] FALLBACK NFL ROUTE | "
                        f"file={Path(__file__).resolve()} | sections={live_section_names}"
                    )
                    self.build_nfl_hint_board(middle_frame)
                elif detected_style == "nba":
                    self.build_nba_hint_board(middle_frame)
                else:
                    self.build_hint_board(middle_frame)

        self.build_guess_controls()

    def build_scoreboard_panel(self, parent):
        left_panel = ctk.CTkScrollableFrame(
            parent,
            width=260,
            height=440,
        )
        left_panel.pack(side="left", fill="y", padx=10, pady=10)

        score_title = ctk.CTkLabel(
            left_panel,
            text="SCOREBOARD",
            font=("Arial", 22, "bold"),
        )
        score_title.pack(pady=(15, 2))

        forfeit_note = ctk.CTkLabel(
            left_panel,
            text="FORFEIT is available on the current player's turn",
            font=("Arial", 11),
            text_color="#999999",
            wraplength=215,
            justify="center",
        )
        forfeit_note.pack(pady=(0, 8))

        for index, player in enumerate(self.players):
            color = self.color_map[player["color"]]
            is_forfeited = player.get("forfeited", False)
            is_eliminated = player.get("eliminated", False)
            is_current = (
                index == self.current_player_index
                and not is_eliminated
                and not is_forfeited
            )

            if is_forfeited:
                status_text = "FORFEITED"
            elif is_eliminated:
                status_text = "ELIMINATED"
            else:
                status_text = ""

            card = ctk.CTkFrame(
                left_panel,
                width=215,
                fg_color="#252525",
                border_width=2 if is_current else 1,
                border_color=color if is_current else "#444444",
                corner_radius=10,
            )
            card.pack(fill="x", padx=8, pady=6)

            display_color = "#777777" if is_eliminated else color
            name_text = player["name"] + ("  ← TURN" if is_current else "")

            name_label = ctk.CTkLabel(
                card,
                text=name_text,
                font=("Arial", 17, "bold"),
                text_color=display_color,
                anchor="w",
                wraplength=190,
            )
            name_label.pack(fill="x", padx=10, pady=(8, 0))

            score_label = ctk.CTkLabel(
                card,
                text=f"Score: {player['score']}",
                font=("Arial", 15, "bold"),
                text_color=display_color,
                anchor="w",
            )
            score_label.pack(fill="x", padx=10, pady=(1, 4))

            # Strikes get their own high-contrast badge and are deliberately
            # not colored with any of the player colors.
            if player["strikes"]:
                if player["strikes"] > 6:
                    strikes_text = f"{player['strikes']} Strikes"
                else:
                    strikes_text = "   ".join("X" for _ in range(player["strikes"]))

                strikes_label = ctk.CTkLabel(
                    card,
                    text=strikes_text,
                    font=("Arial", 27, "bold"),
                    text_color=COLOR_STRIKE,
                    fg_color=COLOR_STRIKE_BG,
                    corner_radius=7,
                    height=36,
                )
            else:
                strikes_label = ctk.CTkLabel(
                    card,
                    text="—",
                    font=("Arial", 21, "bold"),
                    text_color="#777777",
                    fg_color="#202020",
                    corner_radius=7,
                    height=32,
                )

            strikes_label.pack(fill="x", padx=10, pady=(0, 7))

            if status_text:
                status_label = ctk.CTkLabel(
                    card,
                    text=status_text,
                    font=("Arial", 12, "bold"),
                    text_color="#888888",
                )
                status_label.pack(pady=(0, 7))

    def build_ranked_list_board(self, parent, final_reveal=False):
        board_frame = ctk.CTkScrollableFrame(
            parent,
            width=730,
            height=440,
            orientation="horizontal",
        )
        board_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        rows_per_column = 8
        total_columns = max(
            1,
            (len(self.answers) + rows_per_column - 1) // rows_per_column,
        )

        for column in range(total_columns):
            board_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="ranked_answer_columns",
                minsize=315,
            )

        for slot_index, answer in enumerate(self.answers):
            grid_row = slot_index % rows_per_column
            grid_column = slot_index // rows_per_column

            is_selected = (
                not final_reveal
                and self.require_answer_selection
                and slot_index == self.selected_answer_index
            )

            if slot_index in self.guessed_by:
                player_index = self.guessed_by[slot_index]
                player = self.players[player_index]
                text_color = self.color_map[player["color"]]
                display_text = f"{slot_index + 1}. {answer}"
            elif final_reveal:
                text_color = COLOR_UNFOUND
                display_text = f"{slot_index + 1}. {answer}"
            else:
                text_color = "#ffffff" if is_selected else "#aaaaaa"
                display_text = f"{slot_index + 1}. ______"

            if self.require_answer_selection and not final_reveal:
                button_color = "#1f6aa5" if is_selected else "#2b2b2b"
                answer_widget = ctk.CTkButton(
                    board_frame,
                    text=display_text,
                    font=("Arial", 19, "bold"),
                    text_color=text_color,
                    fg_color=button_color,
                    hover_color="#3b3b3b",
                    anchor="w",
                    height=38,
                    command=lambda idx=slot_index: self.select_answer_item(idx),
                )
            else:
                answer_widget = ctk.CTkLabel(
                    board_frame,
                    text=display_text,
                    font=("Arial", 19, "bold"),
                    text_color=text_color,
                    anchor="w",
                    height=38,
                )

            answer_widget.grid(
                row=grid_row,
                column=grid_column,
                sticky="ew",
                padx=10,
                pady=3,
            )

    def build_hint_board(self, parent, final_reveal=False):
        live_section_names = [
            self.normalize(section.get("name", ""))
            for section in self.hint_sections
        ]
        if "nfl teams" in live_section_names:
            self.build_nfl_hint_board(parent, final_reveal=final_reveal)
            return
        if "nba teams" in live_section_names:
            self.build_nba_hint_board(parent, final_reveal=final_reveal)
            return

        detected_style = self.detect_hint_board_style()
        if detected_style == "nfl":
            self.build_nfl_hint_board(parent, final_reveal=final_reveal)
            return
        if detected_style == "nba":
            self.build_nba_hint_board(parent, final_reveal=final_reveal)
            return

        board_frame = ctk.CTkScrollableFrame(
            parent,
            width=760,
            height=440,
            orientation="horizontal",
        )
        board_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        flat_items = []
        section_names = []
        for section in self.hint_sections:
            section_name = section.get("name", "Hints")
            if section_name not in section_names:
                section_names.append(section_name)
            for item in section.get("items", []):
                flat_items.append(item)

        rows_per_column = 9
        total_columns = max(
            1,
            (len(flat_items) + rows_per_column - 1) // rows_per_column,
        )

        for column in range(total_columns):
            board_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="hint_answer_columns",
                minsize=285,
            )

        heading_text = " • ".join(section_names) if section_names else "Hints"
        section_label = ctk.CTkLabel(
            board_frame,
            text=heading_text,
            font=("Arial", 22, "bold"),
            anchor="w",
        )
        section_label.grid(
            row=0,
            column=0,
            columnspan=total_columns,
            sticky="ew",
            padx=12,
            pady=(8, 6),
        )

        for item_index, item in enumerate(flat_items):
            grid_row = 1 + (item_index % rows_per_column)
            grid_column = item_index // rows_per_column

            is_selected = (
                not final_reveal
                and self.require_answer_selection
                and item_index == self.selected_answer_index
            )

            if item_index in self.guessed_by:
                player_index = self.guessed_by[item_index]
                player = self.players[player_index]
                text_color = self.color_map[player["color"]]
                display_text = f"{item['hint']}: {item['answer']}"
            elif final_reveal:
                text_color = COLOR_UNFOUND
                display_text = f"{item['hint']}: {item['answer']}"
            else:
                text_color = "#ffffff" if is_selected else "#aaaaaa"
                display_text = f"{item['hint']}: ______"

            if self.require_answer_selection and not final_reveal:
                button_color = "#1f6aa5" if is_selected else "#2b2b2b"
                slot_widget = ctk.CTkButton(
                    board_frame,
                    text=display_text,
                    font=("Arial", 16, "bold"),
                    text_color=text_color,
                    fg_color=button_color,
                    hover_color="#3b3b3b",
                    anchor="w",
                    height=34,
                    command=lambda idx=item_index: self.select_answer_item(idx),
                )
            else:
                slot_widget = ctk.CTkLabel(
                    board_frame,
                    text=display_text,
                    font=("Arial", 16, "bold"),
                    text_color=text_color,
                    anchor="w",
                    height=34,
                )

            slot_widget.grid(
                row=grid_row,
                column=grid_column,
                sticky="ew",
                padx=8,
                pady=3,
            )

    def build_nfl_hint_board(self, parent, final_reveal=False):
        """Render exactly the NFL-team hint slots stored in the quiz.

        The same team may appear more than once, and the quiz may contain any
        subset of NFL teams. Each item keeps its own slot index.
        """
        board_frame = ctk.CTkScrollableFrame(
            parent,
            width=760,
            height=440,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=12,
        )
        board_frame.pack(side="right", fill="both", expand=True, padx=6, pady=6)

        columns = 4
        for column in range(columns):
            board_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="nfl_flexible_columns",
                minsize=135,
            )

        for slot_index, item in enumerate(self.hint_items):
            grid_row = slot_index // columns
            grid_column = slot_index % columns

            team_name = self.canonical_team_name(item.get("hint", ""), "nfl")
            display_team_name = team_name or item.get("hint", "NFL Team")

            is_selected = (
                not final_reveal
                and self.require_answer_selection
                and slot_index == self.selected_answer_index
            )
            is_answered = slot_index in self.guessed_by

            if is_selected:
                card_color = "#1f6aa5"
                border_color = "#66b5ff"
                border_width = 2
            else:
                card_color = "#162235"
                border_color = "#334a69"
                border_width = 1

            card = ctk.CTkFrame(
                board_frame,
                fg_color=card_color,
                border_color=border_color,
                border_width=border_width,
                corner_radius=8,
                height=68,
            )
            card.grid(
                row=grid_row,
                column=grid_column,
                padx=4,
                pady=4,
                sticky="nsew",
            )
            card.grid_propagate(False)

            logo = self.get_nfl_logo(team_name, size=(54, 35)) if team_name else None
            logo_label = ctk.CTkLabel(
                card,
                text="" if logo else "?",
                image=logo,
                font=("Arial", 19, "bold"),
                text_color="#ff8b8b" if not logo else "#ffffff",
                width=58,
                height=37,
            )
            logo_label.pack(pady=(3, 0))

            if is_answered:
                player_index = self.guessed_by[slot_index]
                player = self.players[player_index]
                answer_text = item["answer"]
                answer_color = self.color_map[player["color"]]
            elif final_reveal:
                answer_text = item["answer"]
                answer_color = COLOR_UNFOUND
            else:
                answer_text = "———"
                answer_color = "#ffffff" if is_selected else "#727272"

            answer_label = ctk.CTkLabel(
                card,
                text=answer_text,
                font=("Arial", 10, "bold"),
                text_color=answer_color,
                height=18,
                wraplength=125,
            )
            answer_label.pack(fill="x", padx=3, pady=(0, 2))

            # A tiny team-name fallback is useful if an older saved quiz contains a
            # bad/obsolete hint and no logo can be found.
            if not logo:
                team_label = ctk.CTkLabel(
                    card,
                    text=display_team_name,
                    font=("Arial", 8),
                    text_color="#9aa3b2",
                    height=10,
                    wraplength=120,
                )
                team_label.pack(fill="x", padx=2, pady=(0, 2))
            else:
                team_label = None

            if self.require_answer_selection and not final_reveal:
                click_action = lambda event, idx=slot_index: self.select_answer_item(idx)
                card.bind("<Button-1>", click_action)
                logo_label.bind("<Button-1>", click_action)
                answer_label.bind("<Button-1>", click_action)
                if team_label is not None:
                    team_label.bind("<Button-1>", click_action)

    def build_nba_hint_board(self, parent, final_reveal=False):
        """Render exactly the NBA-team hint slots stored in the quiz.

        Subsets and repeated teams are supported; every saved slot is rendered in
        quiz order and receives its own logo tile.
        """
        board_frame = ctk.CTkScrollableFrame(
            parent,
            width=760,
            height=440,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=12,
        )
        board_frame.pack(side="right", fill="both", expand=True, padx=6, pady=6)

        columns = 5
        for column in range(columns):
            board_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="nba_flexible_columns",
                minsize=110,
            )

        for slot_index, item in enumerate(self.hint_items):
            grid_row = slot_index // columns
            grid_column = slot_index % columns

            team_name = self.canonical_team_name(item.get("hint", ""), "nba")
            display_team_name = team_name or item.get("hint", "NBA Team")

            is_selected = (
                not final_reveal
                and self.require_answer_selection
                and slot_index == self.selected_answer_index
            )
            is_answered = slot_index in self.guessed_by

            if is_selected:
                card_color = "#1f6aa5"
                border_color = "#66b5ff"
                border_width = 2
            else:
                card_color = "#162235"
                border_color = "#334a69"
                border_width = 1

            card = ctk.CTkFrame(
                board_frame,
                fg_color=card_color,
                border_color=border_color,
                border_width=border_width,
                corner_radius=8,
                height=76,
            )
            card.grid(
                row=grid_row,
                column=grid_column,
                padx=4,
                pady=4,
                sticky="nsew",
            )
            card.grid_propagate(False)

            logo = self.get_nba_logo(team_name, size=(44, 44)) if team_name else None
            logo_label = ctk.CTkLabel(
                card,
                text="" if logo else "?",
                image=logo,
                font=("Arial", 18, "bold"),
                text_color="#ff8b8b" if not logo else "#ffffff",
                width=48,
                height=46,
            )
            logo_label.pack(pady=(3, 0))

            if is_answered:
                player_index = self.guessed_by[slot_index]
                player = self.players[player_index]
                answer_text = item["answer"]
                answer_color = self.color_map[player["color"]]
            elif final_reveal:
                answer_text = item["answer"]
                answer_color = COLOR_UNFOUND
            else:
                answer_text = "———"
                answer_color = "#ffffff" if is_selected else "#777777"

            answer_label = ctk.CTkLabel(
                card,
                text=answer_text,
                font=("Arial", 9, "bold"),
                text_color=answer_color,
                height=18,
                wraplength=100,
            )
            answer_label.pack(fill="x", padx=2, pady=(0, 2))

            if not logo:
                team_label = ctk.CTkLabel(
                    card,
                    text=display_team_name,
                    font=("Arial", 8),
                    text_color="#9aa3b2",
                    height=10,
                    wraplength=98,
                )
                team_label.pack(fill="x", padx=2, pady=(0, 2))
            else:
                team_label = None

            if self.require_answer_selection and not final_reveal:
                click_action = lambda event, idx=slot_index: self.select_answer_item(idx)
                card.bind("<Button-1>", click_action)
                logo_label.bind("<Button-1>", click_action)
                answer_label.bind("<Button-1>", click_action)
                if team_label is not None:
                    team_label.bind("<Button-1>", click_action)

    def build_guess_controls(self):
        bottom_frame = ctk.CTkFrame(self, fg_color=COLOR_PANEL, border_width=1, border_color=COLOR_PANEL_BORDER, corner_radius=14)
        bottom_frame.pack(fill="x", padx=20, pady=(6, 10))

        current_player = self.players[self.current_player_index]
        current_color = self.color_map[current_player["color"]]

        if self.require_answer_selection and self.selected_answer_index is not None:
            answer_data = self.get_answer_data(self.selected_answer_index)
            selected_text = f" for {answer_data['label']}"
        elif self.require_answer_selection:
            selected_text = " — pick a spot first"
        else:
            selected_text = ""

        turn_label = ctk.CTkLabel(
            bottom_frame,
            text=f"{current_player['name']}'s Guess{selected_text}:",
            font=("Arial", 17, "bold"),
            text_color=current_color,
            width=245,
            wraplength=245,
            justify="left",
        )
        turn_label.pack(side="left", padx=(10, 5), pady=8)

        self.guess_entry = ctk.CTkEntry(
            bottom_frame,
            width=250,
            height=42,
            font=("Arial", 18),
            placeholder_text="Enter guess",
        )
        self.guess_entry.pack(side="left", padx=5, pady=8)

        # If a player tried to answer before selecting a spot, keep their guess
        # here while the big warning is shown.
        if self.pending_guess_text:
            self.guess_entry.insert(0, self.pending_guess_text)
            self.guess_entry.icursor("end")

        self.guess_entry.focus()
        self.guess_entry.bind("<Return>", lambda event: self.submit_guess())

        submit_button = ctk.CTkButton(
            bottom_frame,
            text="Submit",
            font=("Arial", 16, "bold"),
            width=110,
            height=42,
            command=self.submit_guess,
        )
        submit_button.pack(side="left", padx=4, pady=8)

        forfeit_button = ctk.CTkButton(
            bottom_frame,
            text="FORFEIT",
            font=("Arial", 15, "bold"),
            width=105,
            height=42,
            fg_color="#9b4d00",
            hover_color="#bd6200",
            command=self.forfeit_current_player,
        )
        forfeit_button.pack(side="left", padx=4, pady=8)

        undo_button = ctk.CTkButton(
            bottom_frame,
            text="Undo",
            font=("Arial", 15),
            width=78,
            height=42,
            command=self.undo_last_guess,
        )
        undo_button.pack(side="left", padx=4, pady=8)

        end_button = ctk.CTkButton(
            bottom_frame,
            text="End Game",
            font=("Arial", 15),
            width=100,
            height=42,
            fg_color="#8b0000",
            hover_color="#a00000",
            command=lambda: self.end_game(ended_early=True),
        )
        end_button.pack(side="left", padx=4, pady=8)


    def show_final_board(self):
        """Reveal the completed board while preserving who found each answer."""
        self.clear_screen()
        self.setup_shared_background(darken=72)

        title = ctk.CTkLabel(
            self,
            text="FINAL BOARD",
            font=("Arial", 34, "bold"),
            text_color=COLOR_TEXT,
        )
        title.pack(pady=(16, 3))

        category_label = ctk.CTkLabel(
            self,
            text=self.category,
            font=("Arial", 17, "bold"),
            text_color=COLOR_GOLD,
            wraplength=900,
        )
        category_label.pack(pady=(0, 6))

        legend = ctk.CTkFrame(
            self,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=10,
        )
        legend.pack(pady=(0, 5))

        for player in self.players:
            item = ctk.CTkLabel(
                legend,
                text=f"● {player['name']}",
                font=("Arial", 12, "bold"),
                text_color=self.color_map[player["color"]],
            )
            item.pack(side="left", padx=9, pady=5)

        unfound_item = ctk.CTkLabel(
            legend,
            text="● UNFOUND",
            font=("Arial", 12, "bold"),
            text_color=COLOR_UNFOUND,
        )
        unfound_item.pack(side="left", padx=9, pady=5)

        board_shell = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )
        board_shell.pack(fill="both", expand=True, padx=25, pady=5)

        if self.game_mode == "ranked_list":
            self.build_ranked_list_board(board_shell, final_reveal=True)
        elif self.game_mode == "hint_board":
            live_section_names = [
                self.normalize(section.get("name", ""))
                for section in self.hint_sections
            ]

            if "nfl teams" in live_section_names:
                self.build_nfl_hint_board(board_shell, final_reveal=True)
            elif "nba teams" in live_section_names:
                self.build_nba_hint_board(board_shell, final_reveal=True)
            else:
                detected_style = self.detect_hint_board_style()
                if detected_style == "nfl":
                    self.build_nfl_hint_board(board_shell, final_reveal=True)
                elif detected_style == "nba":
                    self.build_nba_hint_board(board_shell, final_reveal=True)
                else:
                    self.build_hint_board(board_shell, final_reveal=True)

        button_row = ctk.CTkFrame(self, fg_color="transparent")
        button_row.pack(pady=(2, 10))

        back_results = ctk.CTkButton(
            button_row,
            text="BACK TO RESULTS",
            font=("Arial", 15, "bold"),
            width=185,
            height=40,
            fg_color=COLOR_BLUE,
            hover_color=COLOR_BLUE_HOVER,
            command=lambda: self.end_game(**self.last_end_state),
        )
        back_results.pack(side="left", padx=5)

        quiz_bank_button = ctk.CTkButton(
            button_row,
            text="QUIZ BANK",
            font=("Arial", 15, "bold"),
            width=145,
            height=40,
            fg_color="#172949",
            hover_color="#203a66",
            command=self.show_quiz_bank_menu,
        )
        quiz_bank_button.pack(side="left", padx=5)

        main_menu_button = ctk.CTkButton(
            button_row,
            text="MAIN MENU",
            font=("Arial", 15, "bold"),
            width=145,
            height=40,
            fg_color=COLOR_GOLD,
            hover_color=COLOR_GOLD_HOVER,
            text_color="#111111",
            command=self.show_main_menu,
        )
        main_menu_button.pack(side="left", padx=5)

    # -------------------------
    # END GAME
    # -------------------------
    def end_game(
        self,
        ended_early=False,
        mathematically_over=False,
        forfeit_ended=False,
    ):
        self.last_end_state = {
            "ended_early": ended_early,
            "mathematically_over": mathematically_over,
            "forfeit_ended": forfeit_ended,
        }

        self.clear_screen()
        self.setup_shared_background(darken=68)

        if forfeit_ended:
            title_text = "Game Ended by Forfeit"
        elif ended_early:
            title_text = "Game Ended Early"
        elif mathematically_over:
            title_text = "Game Mathematically Clinched"
        else:
            title_text = "Game Complete"

        title = ctk.CTkLabel(
            self,
            text=title_text,
            font=("Arial", 38, "bold"),
        )
        title.pack(pady=(24, 6))

        category_label = ctk.CTkLabel(
            self,
            text=self.category,
            font=("Arial", 20),
            wraplength=900,
        )
        category_label.pack(pady=5)

        if mathematically_over:
            clinch_note = ctk.CTkLabel(
                self,
                text=(
                    f"The winner could no longer be caught with "
                    f"{self.remaining_answer_count()} answers remaining."
                ),
                font=("Arial", 15),
                text_color="#bbbbbb",
            )
            clinch_note.pack(pady=4)

        score_title = ctk.CTkLabel(
            self,
            text="Final Score",
            font=("Arial", 26, "bold"),
            text_color=COLOR_GOLD,
        )
        score_title.pack(pady=(12, 8))

        score_frame = ctk.CTkScrollableFrame(
            self,
            width=650,
            height=285,
            fg_color=COLOR_PANEL,
            border_width=1,
            border_color=COLOR_PANEL_BORDER,
            corner_radius=14,
        )
        score_frame.pack(pady=5)

        for player in self.players:
            color = self.color_map[player["color"]]
            if player.get("forfeited", False):
                status_note = " — Forfeited"
            elif player.get("eliminated", False):
                status_note = " — Eliminated"
            else:
                status_note = ""

            player_text = (
                f"{player['name']}: {player['score']} points, "
                f"{player['strikes']} strike{'s' if player['strikes'] != 1 else ''}"
                f"{status_note}"
            )

            player_label = ctk.CTkLabel(
                score_frame,
                text=player_text,
                font=("Arial", 20, "bold"),
                text_color="#777777" if player.get("forfeited", False) else color,
            )
            player_label.pack(pady=7)

        eligible_players = [
            player
            for player in self.players
            if not player.get("forfeited", False)
        ]

        if not eligible_players:
            result_label = ctk.CTkLabel(
                self,
                text="No winner — every player forfeited",
                font=("Arial", 22, "bold"),
            )
        else:
            highest_score = max(player["score"] for player in eligible_players)
            winners = [
                player
                for player in eligible_players
                if player["score"] == highest_score
            ]

            if len(winners) == 1:
                winner = winners[0]
                result_label = ctk.CTkLabel(
                    self,
                    text=f"Winner: {winner['name']}",
                    font=("Arial", 24, "bold"),
                    text_color=self.color_map[winner["color"]],
                )
            else:
                tied_names = ", ".join(player["name"] for player in winners)
                result_label = ctk.CTkLabel(
                    self,
                    text=f"Tie: {tied_names}",
                    font=("Arial", 22, "bold"),
                    wraplength=900,
                )

        result_label.pack(pady=10)

        button_row = ctk.CTkFrame(self, fg_color="transparent")
        button_row.pack(pady=6)

        view_board_button = ctk.CTkButton(
            button_row,
            text="VIEW FINAL BOARD",
            font=("Arial", 16, "bold"),
            width=205,
            height=44,
            fg_color=COLOR_GOLD,
            hover_color=COLOR_GOLD_HOVER,
            text_color="#111111",
            command=self.show_final_board,
        )
        view_board_button.pack(side="left", padx=5)

        quiz_bank_button = ctk.CTkButton(
            button_row,
            text="BACK TO QUIZ BANK",
            font=("Arial", 16, "bold"),
            width=205,
            height=44,
            fg_color=COLOR_BLUE,
            hover_color=COLOR_BLUE_HOVER,
            command=self.show_quiz_bank_menu,
        )
        quiz_bank_button.pack(side="left", padx=5)

        main_menu_button = ctk.CTkButton(
            button_row,
            text="MAIN MENU",
            font=("Arial", 16, "bold"),
            width=150,
            height=44,
            fg_color="#172949",
            hover_color="#203a66",
            command=self.show_main_menu,
        )
        main_menu_button.pack(side="left", padx=5)

if __name__ == "__main__":
    app = PQTriviaApp()
    app.mainloop()