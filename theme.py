from applyCRT import apply_crt_green_effect


class ThemeManager:
    def __init__(self):
        self.current_theme_index = 0
        
        self.themes = {

        
        "dark": {
        "name": "Dark Theme",
        "bg_primary": "#2c2c2c",        # DARK GREY
        "bg_secondary": "#3c3c3c",      # MEDIUM DARK GREY
        "bg_tertiary": "#4c4c4c",       # MEDIUM GREY
        "fg_primary": "#ffffff",        # WHITE
        "fg_secondary": "#cccccc",      # LIGHT GREY
        "fg_accent": "#0078d4",         # BLUE
        "listbox_bg": "#2c2c2c",        # DARK GREY
        "listbox_fg": "#ffffff",        # WHITE
        "listbox_select_bg": "#0078d4", # BLUE
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#3c3c3c",    # MEDIUM DARK GREY
        "button_bg": "#80B2D9", # BLUE
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#106ebe",      # DARKER BLUE
        "entry_bg": "#3c3c3c",          # MEDIUM DARK GREY
        "entry_fg": "#ffffff",          # WHITE
        "entry_border": "#5c5c5c",      # MEDIUM DARK GREY
        "warning_bg": "#dc3545",        # RED
        "success_bg": "#C9C9C9",  # GREY
        "image_effect": "crt_rgb"
    },

    "spotify": {
        "name": "Spotify Green",
        "bg_primary": "#191414",        # VERY DARK GREY
        "bg_secondary": "#212121",      # DARK GREY
        "bg_tertiary": "#2a2a2a",       # DARK GREY
        "fg_primary": "#ffffff",        # WHITE
        "fg_secondary": "#b3b3b3",      # LIGHT GREY
        "fg_accent": "#1db954",         # SPOTIFY GREEN
        "listbox_bg": "#191414",        # VERY DARK GREY
        "listbox_fg": "#ffffff",        # WHITE
        "listbox_select_bg": "#1db954", # SPOTIFY GREEN
        "listbox_select_fg": "#000000", # BLACK
        "listbox_alt_bg": "#212121",    # DARK GREY
        "button_bg": "#1db954",         # SPOTIFY GREEN
        "button_fg": "#000000",         # BLACK
        "button_hover": "#1ed760",      # BRIGHT GREEN
        "entry_bg": "#2a2a2a",          # DARK GREY
        "entry_fg": "#ffffff",          # WHITE
        "entry_border": "#404040",      # MEDIUM DARK GREY
        "warning_bg": "#e22134",        # RED
        "success_bg": "#1db954",         # SPOTIFY GREEN
        "image_effect": "crt_rgb"
    },

    "ocean": {
        "name": "Ocean Blue",
        "bg_primary": "#0f172a",        # VERY DARK BLUE
        "bg_secondary": "#1e293b",      # DARK BLUE GREY
        "bg_tertiary": "#334155",       # BLUE GREY
        "fg_primary": "#f8fafc",        # OFF WHITE
        "fg_secondary": "#cbd5e1",      # LIGHT BLUE GREY
        "fg_accent": "#0ea5e9",         # BRIGHT BLUE
        "listbox_bg": "#0f172a",        # VERY DARK BLUE
        "listbox_fg": "#f8fafc",        # OFF WHITE
        "listbox_select_bg": "#0ea5e9", # BRIGHT BLUE
        "listbox_select_fg": "#0f172a", # VERY DARK BLUE
        "listbox_alt_bg": "#1e293b",    # DARK BLUE GREY
        "button_bg": "#0ea5e9",         # BRIGHT BLUE
        "button_fg": "#0f172a",         # VERY DARK BLUE
        "button_hover": "#0284c7",      # BLUE
        "entry_bg": "#1e293b",          # DARK BLUE GREY
        "entry_fg": "#f8fafc",          # OFF WHITE
        "entry_border": "#334155",      # BLUE GREY
        "warning_bg": "#ef4444",        # RED
        "success_bg": "#22c55e",         # GREEN
        "image_effect": "crt_rgb"
    },

    "sunset": {
        "name": "Sunset Orange",
        "bg_primary": "#1a0b0b",        # VERY DARK BROWN
        "bg_secondary": "#2d1b1b",      # DARK BROWN
        "bg_tertiary": "#3d2525",       # MEDIUM DARK BROWN
        "fg_primary": "#fff7ed",        # CREAM WHITE
        "fg_secondary": "#fed7aa",      # LIGHT PEACH
        "fg_accent": "#f97316",         # ORANGE
        "listbox_bg": "#1a0b0b",        # VERY DARK BROWN
        "listbox_fg": "#fff7ed",        # CREAM WHITE
        "listbox_select_bg": "#f97316", # ORANGE
        "listbox_select_fg": "#1a0b0b", # VERY DARK BROWN
        "listbox_alt_bg": "#2d1b1b",    # DARK BROWN
        "button_bg": "#f97316",         # ORANGE
        "button_fg": "#1a0b0b",         # VERY DARK BROWN
        "button_hover": "#ea580c",      # DARK ORANGE
        "entry_bg": "#2d1b1b",          # DARK BROWN
        "entry_fg": "#fff7ed",          # CREAM WHITE
        "entry_border": "#3d2525",      # MEDIUM DARK BROWN
        "warning_bg": "#ef4444",        # RED
        "success_bg": "#22c55e",         # GREEN
        "image_effect": "crt_rgb"
    },

    "gameboy_classic": {
        "name": "Game Boy Classic",
        "bg_primary": "#a3a3a3",        # GAMEBOY GREEN
        "bg_secondary": "#9bbc0f",      # DARK GREEN
        "bg_tertiary": "#7A7A7A",       # GREY
        "fg_primary": "#2c2c2c",        # DARK GREY
        "fg_secondary": "#4c4c4c",      # MEDIUM GREY
        "fg_accent": "#8b4a8b",         # PURPLE
        "listbox_bg": "#9bbc0f",        # GAME BOY GREEN
        "listbox_fg": "#0f380f",        # DARK GREEN
        "listbox_select_bg": "#8b4a8b", # PURPLE
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#8bac0f",    # LIME GREEN
        "button_bg": "#8b4a8b",         # PURPLE
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#9b5a9b",      # LIGHT PURPLE
        "entry_bg": "#7A7A7A",          # GREY
        "entry_fg": "#2c2c2c",          # DARK GREY
        "entry_border": "#7A7A7A",      # GREY
        "warning_bg": "#d32f2f",        # RED
        "success_bg": "#8bac0f",         # LIME GREEN
        "image_effect": "crt_green"
    },

    "walkman_blue": {
        "name": "Walkman Blue",
        "bg_primary": "#5c6bc0",        # BLUE PURPLE
        "bg_secondary": "#121212",      # BLACK
        "bg_tertiary": "#5c6bc0",       # DARK BLUE
        "fg_primary": "#ffffff",        # WHITE
        "fg_secondary": "#e8eaf6",      # LIGHT BLUE WHITE
        "fg_accent": "#ff9800",         # ORANGE
        "listbox_bg": "#7986cb",        # LIGHT BLUE PURPLE
        "listbox_fg": "#ffffff",        # WHITE
        "listbox_select_bg": "#ff9800", # ORANGE
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#9fa8da",    # VERY LIGHT BLUE PURPLE
        "button_bg": "#ff9800",         # ORANGE
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#ffb74d",      # LIGHT ORANGE
        "entry_bg": "#c5cae9",          # VERY LIGHT BLUE
        "entry_fg": "#1a237e",          # DARK BLUE
        "entry_border": "#9c27b0",      # PURPLE
        "warning_bg": "#d32f2f",        # RED
        "success_bg": "#4caf50",         # GREEN
        "image_effect": "crt_rgb"
    },

    "aiwa_silver": {
        "name": "Aiwa Silver",
        "bg_primary": "#bdbdbd",        # SILVER GREY
        "bg_secondary": "#9e9e9e",      # GREY
        "bg_tertiary": "#616161",       # DARK GREY
        "fg_primary": "#212121",        # VERY DARK GREY
        "fg_secondary": "#424242",      # DARK GREY
        "fg_accent": "#e53935",         # RED
        "listbox_bg": "#eeeeee",        # LIGHT GREY
        "listbox_fg": "#212121",        # VERY DARK GREY
        "listbox_select_bg": "#e53935", # RED
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#f5f5f5",    # VERY LIGHT GREY
        "button_bg": "#e53935",         # RED
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#f44336",      # LIGHT RED
        "entry_bg": "#fafafa",          # OFF WHITE
        "entry_fg": "#212121",          # VERY DARK GREY
        "entry_border": "#757575",      # MEDIUM GREY
        "warning_bg": "#ff5722",        # ORANGE RED
        "success_bg": "#4caf50",         # GREEN
        "image_effect": "crt_rgb"
    },

    "terminal_matrix": {
        "name": "Terminal Matrix",
        "bg_primary": "#0a1a2e",        # VERY DARK BLUE
        "bg_secondary": "#16213e",      # DARK BLUE
        "bg_tertiary": "#1e3a5f",       # MEDIUM DARK BLUE
        "fg_primary": "#00ff99",        # MATRIX GREEN
        "fg_secondary": "#4dffb8",      # LIGHT MATRIX GREEN
        "fg_accent": "#00ccff",         # CYAN BLUE
        "listbox_bg": "#0a1a2e",        # VERY DARK BLUE
        "listbox_fg": "#00ff99",        # MATRIX GREEN
        "listbox_select_bg": "#00ccff", # CYAN BLUE
        "listbox_select_fg": "#0a1a2e", # VERY DARK BLUE
        "listbox_alt_bg": "#16213e",    # DARK BLUE
        "button_bg": "#00ccff",         # CYAN BLUE
        "button_fg": "#0a1a2e",         # VERY DARK BLUE
        "button_hover": "#33d6ff",      # LIGHT CYAN
        "entry_bg": "#16213e",          # DARK BLUE
        "entry_fg": "#00ff99",          # MATRIX GREEN
        "entry_border": "#1e3a5f",      # MEDIUM DARK BLUE
        "warning_bg": "#ff3366",        # BRIGHT RED
        "success_bg": "#00ff99",         # MATRIX GREEN
        "image_effect": "crt_rgb"
    },

    "vintage_amber": {
        "name": "Vintage Amber",
        "bg_primary": "#2d2d2d",        # DARK GREY
        "bg_secondary": "#404040",      # MEDIUM DARK GREY
        "bg_tertiary": "#595959",       # MEDIUM GREY
        "fg_primary": "#ffb366",        # AMBER ORANGE
        "fg_secondary": "#d4934a",      # DARK AMBER
        "fg_accent": "#66ccff",         # LIGHT BLUE
        "listbox_bg": "#ffb366",        # AMBER ORANGE
        "listbox_fg": "#2d2d2d",        # DARK GREY
        "listbox_select_bg": "#66ccff", # LIGHT BLUE
        "listbox_select_fg": "#2d2d2d", # DARK GREY
        "listbox_alt_bg": "#e6a559",    # LIGHT AMBER
        "button_bg": "#66ccff",         # LIGHT BLUE
        "button_fg": "#2d2d2d",         # DARK GREY
        "button_hover": "#80d4ff",      # LIGHTER BLUE
        "entry_bg": "#404040",          # MEDIUM DARK GREY
        "entry_fg": "#ffb366",          # AMBER ORANGE
        "entry_border": "#595959",      # MEDIUM GREY
        "warning_bg": "#ff4d4d",        # RED
        "success_bg": "#4dff4d",         # GREEN
        "image_effect": "crt_rgb"
    },

    "studio_monitor": {
        "name": "Studio Monitor",
        "bg_primary": "#1a1a1a",        # VERY DARK GREY
        "bg_secondary": "#2e2e2e",      # DARK GREY
        "bg_tertiary": "#424242",       # MEDIUM DARK GREY
        "fg_primary": "#e0e0e0",        # LIGHT GREY
        "fg_secondary": "#b8b8b8",      # MEDIUM LIGHT GREY
        "fg_accent": "#00a8ff",         # ELECTRIC BLUE
        "listbox_bg": "#2e2e2e",        # DARK GREY
        "listbox_fg": "#e0e0e0",        # LIGHT GREY
        "listbox_select_bg": "#00a8ff", # ELECTRIC BLUE
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#3a3a3a",    # SLIGHTLY LIGHTER DARK GREY
        "button_bg": "#00a8ff",         # ELECTRIC BLUE
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#33bbff",      # LIGHT ELECTRIC BLUE
        "entry_bg": "#424242",          # MEDIUM DARK GREY
        "entry_fg": "#e0e0e0",          # LIGHT GREY
        "entry_border": "#606060",      # MEDIUM GREY
        "warning_bg": "#ff5555",        # RED
        "success_bg": "#55ff55",         # GREEN
        "image_effect": "crt_rgb"
    },

    "cyberpunk_neon": {
        "name": "Cyberpunk Neon",
        "bg_primary": "#0d0d23",        # VERY DARK PURPLE
        "bg_secondary": "#1a1a3a",      # DARK PURPLE
        "bg_tertiary": "#2d2d4f",       # MEDIUM DARK PURPLE
        "fg_primary": "#ff00ff",        # MAGENTA
        "fg_secondary": "#cc99ff",      # LIGHT PURPLE
        "fg_accent": "#00ffff",         # CYAN
        "listbox_bg": "#0d0d23",        # VERY DARK PURPLE
        "listbox_fg": "#ff00ff",        # MAGENTA
        "listbox_select_bg": "#00ffff", # CYAN
        "listbox_select_fg": "#0d0d23", # VERY DARK PURPLE
        "listbox_alt_bg": "#1a1a3a",    # DARK PURPLE
        "button_bg": "#00ffff",         # CYAN
        "button_fg": "#0d0d23",         # VERY DARK PURPLE
        "button_hover": "#33ffff",      # LIGHT CYAN
        "entry_bg": "#1a1a3a",          # DARK PURPLE
        "entry_fg": "#ff00ff",          # MAGENTA
        "entry_border": "#2d2d4f",      # MEDIUM DARK PURPLE
        "warning_bg": "#ff0080",        # HOT PINK
        "success_bg": "#80ff00",        # LIME GREEN
        "image_effect": "crt_rgb"
    },

    "forest_earth": {
        "name": "Forest Earth",
        "bg_primary": "#1b2f1b",        # VERY DARK GREEN
        "bg_secondary": "#2d4a2d",      # DARK GREEN
        "bg_tertiary": "#3f5f3f",       # MEDIUM DARK GREEN
        "fg_primary": "#f0f8e8",        # CREAM WHITE
        "fg_secondary": "#c8e6c8",      # LIGHT GREEN
        "fg_accent": "#8bc34a",         # LEAF GREEN
        "listbox_bg": "#1b2f1b",        # VERY DARK GREEN
        "listbox_fg": "#f0f8e8",        # CREAM WHITE
        "listbox_select_bg": "#8bc34a", # LEAF GREEN
        "listbox_select_fg": "#1b2f1b", # VERY DARK GREEN
        "listbox_alt_bg": "#2d4a2d",    # DARK GREEN
        "button_bg": "#8bc34a",         # LEAF GREEN
        "button_fg": "#1b2f1b",         # VERY DARK GREEN
        "button_hover": "#9ccc65",      # LIGHT LEAF GREEN
        "entry_bg": "#2d4a2d",          # DARK GREEN
        "entry_fg": "#f0f8e8",          # CREAM WHITE
        "entry_border": "#3f5f3f",      # MEDIUM DARK GREEN
        "warning_bg": "#d84315",        # BROWN RED
        "success_bg": "#66bb6a",        # GREEN
        "image_effect": "crt_rgb"
    },

    "pastel_dream": {
        "name": "Pastel Dream",
        "bg_primary": "#ff87dd",        # VERY LIGHT PURPLE
        "fg_primary": "#4a154b",        # DARK PURPLE
        "fg_secondary": "#6b1e6d",      # MEDIUM DARK PURPLE
        "fg_accent": "#ff6b9d",         # PINK
        "listbox_bg": "#f0e6ff",        # LIGHT PURPLE
        "listbox_fg": "#4a154b",        # DARK PURPLE
        "listbox_select_bg": "#ff6b9d", # PINK
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#f5f0ff",    # VERY LIGHT PURPLE
        "button_bg": "#ff6b9d",         # PINK
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#ff8bb3",      # LIGHT PINK
        "entry_bg": "#e6dcff",          # MEDIUM LIGHT PURPLE
        "entry_fg": "#4a154b",          # DARK PURPLE
        "entry_border": "#d1c4e9",      # LIGHT PURPLE GREY
        "warning_bg": "#ff5252",        # RED
        "success_bg": "#81c784",        # GREEN
        "image_effect": "crt_rgb"
    },

    "retro_synthwave": {
        "name": "Retro Synthwave",
        "bg_primary": "#0f0f23",        # VERY DARK BLUE
        "bg_secondary": "#1a1a3a",      # DARK BLUE PURPLE
        "bg_tertiary": "#2e2e5a",       # MEDIUM DARK BLUE PURPLE
        "fg_primary": "#ff0080",        # HOT PINK
        "fg_secondary": "#b366d9",      # PURPLE PINK
        "fg_accent": "#00d4ff",         # ELECTRIC BLUE
        "listbox_bg": "#0f0f23",        # VERY DARK BLUE
        "listbox_fg": "#ff0080",        # HOT PINK
        "listbox_select_bg": "#00d4ff", # ELECTRIC BLUE
        "listbox_select_fg": "#0f0f23", # VERY DARK BLUE
        "listbox_alt_bg": "#1a1a3a",    # DARK BLUE PURPLE
        "button_bg": "#00d4ff",         # ELECTRIC BLUE
        "button_fg": "#0f0f23",         # VERY DARK BLUE
        "button_hover": "#33ddff",      # LIGHT ELECTRIC BLUE
        "entry_bg": "#1a1a3a",          # DARK BLUE PURPLE
        "entry_fg": "#ff0080",          # HOT PINK
        "entry_border": "#2e2e5a",      # MEDIUM DARK BLUE PURPLE
        "warning_bg": "#ff3366",        # BRIGHT PINK RED
        "success_bg": "#66ff99",        # NEON GREEN
        "image_effect": "crt_rgb"
    },

    "desert_sand": {
        "name": "Desert Sand",
        "bg_primary": "#3d2914",        # DARK BROWN
        "bg_secondary": "#5d4037",      # MEDIUM BROWN
        "bg_tertiary": "#795548",       # LIGHT BROWN
        "fg_primary": "#fff8e1",        # CREAM WHITE
        "fg_secondary": "#ffcc80",      # LIGHT ORANGE
        "fg_accent": "#ff8f00",         # AMBER ORANGE
        "listbox_bg": "#3d2914",        # DARK BROWN
        "listbox_fg": "#fff8e1",        # CREAM WHITE
        "listbox_select_bg": "#ff8f00", # AMBER ORANGE
        "listbox_select_fg": "#3d2914", # DARK BROWN
        "listbox_alt_bg": "#5d4037",    # MEDIUM BROWN
        "button_bg": "#ff8f00",         # AMBER ORANGE
        "button_fg": "#3d2914",         # DARK BROWN
        "button_hover": "#ffb74d",      # LIGHT AMBER
        "entry_bg": "#5d4037",          # MEDIUM BROWN
        "entry_fg": "#fff8e1",          # CREAM WHITE
        "entry_border": "#795548",      # LIGHT BROWN
        "warning_bg": "#d32f2f",        # RED
        "success_bg": "#8bc34a",        # GREEN
        "image_effect": "crt_rgb"
    },

    "noir_crimson": {
        "name": "Noir Crimson",
        "bg_primary": "#1a1a1a",        # VERY DARK GREY
        "bg_secondary": "#2e2e2e",      # DARK GREY
        "bg_tertiary": "#424242",       # MEDIUM DARK GREY
        "fg_primary": "#f5f5f5",        # OFF WHITE
        "fg_secondary": "#cccccc",      # LIGHT GREY
        "fg_accent": "#dc143c",         # CRIMSON RED
        "listbox_bg": "#1a1a1a",        # VERY DARK GREY
        "listbox_fg": "#f5f5f5",        # OFF WHITE
        "listbox_select_bg": "#dc143c", # CRIMSON RED
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#2e2e2e",    # DARK GREY
        "button_bg": "#dc143c",         # CRIMSON RED
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#e63946",      # LIGHT CRIMSON
        "entry_bg": "#2e2e2e",          # DARK GREY
        "entry_fg": "#f5f5f5",          # OFF WHITE
        "entry_border": "#424242",      # MEDIUM DARK GREY
        "warning_bg": "#ff6b6b",        # LIGHT RED
        "success_bg": "#51cf66",        # GREEN
        "image_effect": "crt_rgb"
    },

    "golden_hour": {
        "name": "Golden Hour",
        "bg_primary": "#2d1810",        # VERY DARK BROWN
        "bg_secondary": "#4a2c20",      # DARK BROWN
        "bg_tertiary": "#66402e",       # MEDIUM BROWN
        "fg_primary": "#fff9e6",        # CREAM WHITE
        "fg_secondary": "#ffd166",      # GOLDEN YELLOW
        "fg_accent": "#f77f00",         # WARM ORANGE
        "listbox_bg": "#2d1810",        # VERY DARK BROWN
        "listbox_fg": "#fff9e6",        # CREAM WHITE
        "listbox_select_bg": "#f77f00", # WARM ORANGE
        "listbox_select_fg": "#2d1810", # VERY DARK BROWN
        "listbox_alt_bg": "#4a2c20",    # DARK BROWN
        "button_bg": "#f77f00",         # WARM ORANGE
        "button_fg": "#2d1810",         # VERY DARK BROWN
        "button_hover": "#ff8500",      # BRIGHT ORANGE
        "entry_bg": "#4a2c20",          # DARK BROWN
        "entry_fg": "#fff9e6",          # CREAM WHITE
        "entry_border": "#66402e",      # MEDIUM BROWN
        "warning_bg": "#e63946",        # RED
        "success_bg": "#43aa8b",        # TEAL GREEN
        "image_effect": "crt_rgb"
    },

    "midnight_purple": {
        "name": "Midnight Purple",
        "bg_primary": "#1a0826",        # VERY DARK PURPLE
        "bg_secondary": "#2d1b3d",      # DARK PURPLE
        "bg_tertiary": "#432956",       # MEDIUM DARK PURPLE
        "fg_primary": "#f3e8ff",        # VERY LIGHT PURPLE
        "fg_secondary": "#c084fc",      # LIGHT PURPLE
        "fg_accent": "#a855f7",         # BRIGHT PURPLE
        "listbox_bg": "#1a0826",        # VERY DARK PURPLE
        "listbox_fg": "#f3e8ff",        # VERY LIGHT PURPLE
        "listbox_select_bg": "#a855f7", # BRIGHT PURPLE
        "listbox_select_fg": "#ffffff", # WHITE
        "listbox_alt_bg": "#2d1b3d",    # DARK PURPLE
        "button_bg": "#a855f7",         # BRIGHT PURPLE
        "button_fg": "#ffffff",         # WHITE
        "button_hover": "#c084fc",      # LIGHT PURPLE
        "entry_bg": "#2d1b3d",          # DARK PURPLE
        "entry_fg": "#f3e8ff",          # VERY LIGHT PURPLE
        "entry_border": "#432956",      # MEDIUM DARK PURPLE
        "warning_bg": "#ef4444",        # RED
        "success_bg": "#22c55e",        # GREEN
        "image_effect": "crt_rgb"
    }}
        
        self.theme_names = list(self.themes.keys())
        self.current_theme = self.themes["dark"]
        self.widgets_to_update = []
        self.theme_change_callback = None


    def apply_image_effect(self, image, effect_type=None):
        if effect_type is None:
            effect_type = self.current_theme.get('image_effect', 'none')
        
        if effect_type == 'crt_green':
            return apply_crt_green_effect(image, rgb_separation=False)
        elif effect_type == 'crt_rgb':
            return apply_crt_green_effect(image, rgb_separation=True)
        else:
            return image

    def get_current_theme(self):
        return self.current_theme
    
    def get_current_theme_name(self):
        return self.current_theme["name"]
    
    def get_background_image(self):
        current_theme = self.get_current_theme()
        return current_theme.get('bg_image', './images/SpotL13.png') 
    
    def get_color(self, color_key):
        return self.current_theme.get(color_key, "#000000")
    
    def cycle_theme(self):
        self.current_theme_index = (self.current_theme_index + 1) % len(self.theme_names)
        theme_name = self.theme_names[self.current_theme_index]
        self.current_theme = self.themes[theme_name]
        self.apply_theme()
        
        if self.theme_change_callback:
            self.theme_change_callback(theme_name, self.current_theme["name"])
        
        return theme_name
    
    def set_theme(self, theme_name):
        if theme_name in self.themes:
            self.current_theme = self.themes[theme_name]
            self.current_theme_index = self.theme_names.index(theme_name)
            self.apply_theme()
            
            if self.theme_change_callback:
                self.theme_change_callback(theme_name, self.current_theme["name"])
    
    def set_theme_change_callback(self, callback):
        self.theme_change_callback = callback
    
    def register_widget(self, widget, widget_type, **options):
        self.widgets_to_update.append({
            'widget': widget,
            'type': widget_type,
            'options': options
        })
    
    def unregister_widget(self, widget):
        self.widgets_to_update = [w for w in self.widgets_to_update if w['widget'] != widget]
    
    def apply_theme(self):
        for widget_info in self.widgets_to_update:
            widget = widget_info['widget']
            widget_type = widget_info['type']
            options = widget_info['options']
            
            try:
                if widget_type == 'main_window':
                    widget.configure(bg=self.get_color('bg_primary'))
                
                elif widget_type == 'frame':
                    bg_color = options.get('bg_type', 'bg_secondary')
                    widget.configure(bg=self.get_color(bg_color))
                
                elif widget_type == 'label':
                    bg_color = options.get('bg_type', 'bg_primary')
                    fg_color = options.get('fg_type', 'fg_primary')
                    
                    widget.configure(bg=self.get_color(bg_color))
                    
                    if 'marquee' not in str(widget):
                        try:
                            widget.configure(fg=self.get_color(fg_color))
                        except:
                            pass
                
                elif widget_type == 'button':
                    widget.configure(
                        bg=self.get_color('button_bg'),
                        fg=self.get_color('button_fg')
                    )
                
                elif widget_type == 'entry':
                    widget.configure(
                        bg=self.get_color('entry_bg'),
                        fg=self.get_color('entry_fg'),
                        insertbackground=self.get_color('fg_primary')
                    )
                
                elif widget_type == 'listbox':
                    widget.configure(
                        bg=self.get_color('listbox_bg'),
                        fg=self.get_color('listbox_fg'),
                        selectbackground=self.get_color('listbox_select_bg'),
                        selectforeground=self.get_color('listbox_select_fg')
                    )
                    # Update alternating colors for existing items
                    self.update_listbox_alternating_colors(widget)
                
                elif widget_type == 'text':
                    widget.configure(
                        bg=self.get_color('entry_bg'),
                        fg=self.get_color('entry_fg'),
                        insertbackground=self.get_color('fg_primary')
                    )
            
            except Exception as e:
                print(f"Error updating widget {widget_type}: {e}")
    
    def update_listbox_alternating_colors(self, listbox):
        try:
            size = listbox.size()
            for i in range(size):
                if i % 2 == 0:
                    listbox.itemconfig(i, 
                        bg=self.get_color('listbox_bg'),
                        fg=self.get_color('listbox_fg')
                    )
                else:
                    listbox.itemconfig(i,
                        bg=self.get_color('listbox_alt_bg'),
                        fg=self.get_color('listbox_fg')
                    )
        except Exception as e:
            print(f"Error updating listbox colors: {e}")
    
    def apply_listbox_item_colors(self, listbox, start_index=0):
        try:
            size = listbox.size()
            for i in range(start_index, size):
                if i % 2 == 0:
                    listbox.itemconfig(i, 
                        bg=self.get_color('listbox_bg'),
                        fg=self.get_color('listbox_fg')
                    )
                else:
                    listbox.itemconfig(i,
                        bg=self.get_color('listbox_alt_bg'),
                        fg=self.get_color('listbox_fg')
                    )
        except Exception as e:
            print(f"Error applying listbox item colors: {e}")
    
    def get_all_theme_names(self):
        return [self.themes[key]["name"] for key in self.theme_names]
    
    def add_custom_theme(self, theme_key, theme_dict):
        self.themes[theme_key] = theme_dict
        self.theme_names = list(self.themes.keys())

