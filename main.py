import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, PhotoImage
from tkmacosx import Button, Marquee
import tkinter.font
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from PIL import Image, ImageTk
import requests
from io import BytesIO
import threading
import os
from dotenv import load_dotenv
import time
from applyCRT import apply_crt_green_effect
from theme import ThemeManager

class SpotifyController:
    def __init__(self):
        #### SPOTIFY-CREDENTIALS
        load_dotenv()
        self.CLIENT_ID = os.getenv('CLIENT_ID')
        self.CLIENT_SECRET = os.getenv('CLIENT_SECRET')
        self.REDIRECT_URI = os.getenv('REDIRECT_URI')
        
        #### SPOTIFY-API
        self.scope = "user-read-currently-playing user-modify-playback-state user-read-playback-state"
        self.sp = None
        
        #### MAIN
        self.root = tk.Tk()
        self.root.title("ꜱᴘᴏᴛ𝚕𝚘𝚏𝚒")
        self.root.geometry("344x500")
        self.root.resizable(False, False)
        
        #### THEME MANAGER
        self.theme_manager = ThemeManager()
        self.theme_manager.set_theme_change_callback(self.on_theme_changed)
        
        self.current_track = None
        self.is_playing = False
        self.artwork_image = ""
        
        self.setup_gui()
        self.register_widgets_with_theme()
        self.theme_manager.apply_theme() 
        self.authenticate()
        
    def authenticate(self):
        try:
            auth_manager = SpotifyOAuth(
                client_id=self.CLIENT_ID,
                client_secret=self.CLIENT_SECRET,
                redirect_uri=self.REDIRECT_URI,
                scope=self.scope
            )
            self.sp = spotipy.Spotify(auth_manager=auth_manager)
            self.status_label.config(text="Connected to Spotify", 
                                   fg=self.theme_manager.get_color('success_bg'))
            self.start_update_loop()
        except Exception as e:
            messagebox.showerror("Authentication Error", 
                               f"Failed to connect to Spotify:\n{str(e)}\n\n"
                               "Please check your credentials in the code.")
            self.status_label.config(text="Authentication Failed", 
                                   fg=self.theme_manager.get_color('warning_bg'))
    
    def check_search_entry(self, event=None):
        if len(self.search_entry.get().strip()) > 0:
            self.search_btn.configure(state='normal')
        else:
            self.search_btn.configure(state='disabled')
            self.results_listbox.place_forget()

    def setup_gui(self):
        
        self.bg_label = tk.Label(self.root)
        self.bg_label.place(x=0, y=0, width=344, height=520)

        #### FONTS
        fonts_dir = os.path.join(os.path.dirname(__file__), "fonts")

        self.root.tk.call('font', 'create', 'WarTextInverse', '-family', os.path.join(fonts_dir, "wartext-inverse.otf"))
        self.root.tk.call('font', 'create', 'NewYorkSmall', '-family', os.path.join(fonts_dir, "NewYorkSmall-Regular"))
        self.root.tk.call('font', 'create', 'ByteBounceFont', '-family', os.path.join(fonts_dir, "ByteBounce.ttf"))
        
        cf = tkinter.font.Font(family="WarTextInverse", size=24)
        cf_small = tkinter.font.Font(family="WarTextInverse", size=18)
        ny = tkinter.font.Font(family="NewYorkSmall", size=18, weight="bold")
        bb = tkinter.font.Font(family="ByteBounceFont", size=20)
        bbSearchBox = tkinter.font.Font(family="ByteBounceFont", size=24)

        self.theme_button = Button(
            self.bg_label,
            text="⚙",
            command=self.toggle_theme,
            width=22,
            height=22,
            borderless=True,
            cursor="hand",
            font=ny
        )
        self.theme_button.place(x=15, y=20)
        

        #### ARTWORK
        self.artwork_label = tk.Label(self.bg_label,  
                                    text="No track playing",
                                    font=cf,
                                    anchor="center"
                                    )
        self.artwork_label.place(x=8, y=60)
        
        #### ROLLING BANNER SCREEN
        self.track_name = Marquee(self.bg_label,  
                                text="No track selected",
                                font=cf,
                                fps=100,
                                bd=1,
                                width=322,
                                )  
        self.track_name.place(x=8, y=400) 
        
        #### SEARCHBOX
        self.search_entry = tk.Entry(self.bg_label, 
                                   font=bbSearchBox,
                                   width=20,
                                   relief="flat",
                                   highlightthickness=0,
                                   insertbackground="green",
                                   justify="center")
        
        self.search_entry.place(x=70, y=18)
        self.search_entry.bind("<Return>", lambda e: self.search_and_play())

        #### SEARCHBOX-BUTTON
        self.search_btn = Button(self.bg_label, 
                               command=self.search_and_play, 
                               text='⌕',
                               width=25,
                               height=25,
                               overrelief='flat', 
                               relief='flat', 
                               borderwidth=1, 
                               highlightthickness=0, 
                               font=ny,
                               focuscolor="", 
                               focusthickness=0,
                               borderless=True,
                               cursor="hand", 
                               anchor=tk.CENTER)

        self.search_btn.configure(state='disabled')
        self.search_btn.place(x=300, y=18)

        self.search_entry.bind('<KeyRelease>', self.check_search_entry)
        self.search_entry.bind('<BackSpace>', self.check_search_entry)
        self.search_entry.bind('<Delete>', self.check_search_entry)

        #### CURRENT STATUS SCREEN
        self.status_label = tk.Label(self.bg_label, 
                                   text="Connecting to Spotify...",
                                   font=cf_small,
                                   width=20,
                                   padx=0,
                                   pady=0)
        self.status_label.place(x=6,y=450)
        
        ##### PLAYBACK BUTTONS
        self.prev_btn = Button(self.bg_label,
                             command=self.previous_track, 
                             text='⏮', 
                             overrelief='sunken',
                             relief='raised',
                             borderwidth=1,
                             font=cf, 
                             width=50, 
                             height=40, 
                             takefocus=0,
                             borderless=0, 
                             cursor="hand",
                             anchor=tk.CENTER)
        self.prev_btn.place(x=180, y=440)

        self.play_pause_btn = Button(self.bg_label,
                                   command=self.toggle_playback, 
                                   text='⏯', 
                                   overrelief='sunken',
                                   relief='raised',
                                   borderwidth=1, 
                                   font=cf,
                                   width=50, 
                                   height=40, 
                                   takefocus=0,
                                   borderless=1,
                                   cursor="hand",
                                   anchor=tk.CENTER)
        self.play_pause_btn.place(x=230, y=440)

        self.next_btn = Button(self.bg_label,
                             command=self.next_track, 
                             text='⏭', 
                             overrelief='sunken',
                             relief='raised',
                             borderwidth=1,
                             font=cf, 
                             width=50, 
                             height=40, 
                             takefocus=0,
                             borderless=1,
                             cursor="hand",
                             anchor=tk.CENTER)
        self.next_btn.place(x=280, y=440)




































        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(self.bg_label,
                                        orient='horizontal',
                                        variable=self.progress_var,
                                        maximum=100,
                                        length=300)
        
        self.progress_bar.place(x=9, y= 380, height=1, width=323)

        #### SONG SELECTION - DISPLAYS IN PLACE OF ALBUM ARTWORK
        self.results_listbox = tk.Listbox(self.bg_label,  
                                        font=bb,
                                        width=36,
                                        height=20,
                                        relief="solid",
                                        cursor="hand",
                                        activestyle="underline"
                                        )
        
        scrollbar = tk.Scrollbar(self.bg_label)
        self.results_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.results_listbox.yview)
                
        self.results_listbox.bind('<<ListboxSelect>>', self.on_track_select)
        self.results_listbox.bind('<Motion>', self.on_listbox_hover)
        self.results_listbox.bind('<Leave>', self.on_listbox_leave)
  

    def on_theme_changed(self, theme_key, theme_name):
      
        
        button_hover = self.theme_manager.get_color('button_hover')
        button_over_fg = self.theme_manager.get_color('fg_primary')
        
        for btn in [self.search_btn, self.prev_btn, self.play_pause_btn, 
                   self.next_btn, self.theme_button]:
            try:
                btn.configure(
                    overbackground=button_hover,
                    overforeground=button_over_fg
                )
            except:
                pass

        disabled_bg = self.theme_manager.get_color('bg_secondary')
        disabled_fg = self.theme_manager.get_color('fg_secondary')
        
        try:
            self.search_btn.configure(
                disabledforeground=disabled_fg,
                disabledbackground=disabled_bg
            )
        except:
            pass

    def register_widgets_with_theme(self):
        
        self.theme_manager.register_widget(self.bg_label, 'frame', bg_type='bg_primary')
        
        self.theme_manager.register_widget(self.theme_button, 'button')
        
        self.theme_manager.register_widget(self.artwork_label, 'label', 
                                         bg_type='bg_primary', fg_type='fg_secondary')
        
        self.theme_manager.register_widget(self.track_name, 'label', 
                                         bg_type='bg_primary', fg_type='fg_primary')
        
        self.theme_manager.register_widget(self.search_entry, 'entry')
        
        self.theme_manager.register_widget(self.search_btn, 'button')
        
        self.theme_manager.register_widget(self.status_label, 'label',
                                         bg_type='bg_secondary', fg_type='fg_secondary')
        
        self.theme_manager.register_widget(self.prev_btn, 'button')
        self.theme_manager.register_widget(self.play_pause_btn, 'button')
        self.theme_manager.register_widget(self.next_btn, 'button')
        
        self.theme_manager.register_widget(self.results_listbox, 'listbox')

    def toggle_theme(self):
        theme_name = self.theme_manager.cycle_theme()
        print(f"Switched to: {self.theme_manager.get_current_theme_name()}")

    def on_theme_changed(self, theme_key, theme_name):
   
        
        button_hover = self.theme_manager.get_color('button_hover')
        button_over_fg = self.theme_manager.get_color('fg_primary')
        
        for btn in [self.search_btn, self.prev_btn, self.play_pause_btn, 
                self.next_btn, self.theme_button]:
            try:
                btn.configure(
                    overbackground=button_hover,
                    overforeground=button_over_fg
                )
            except:
                pass

        
        disabled_bg = self.theme_manager.get_color('bg_secondary')
        disabled_fg = self.theme_manager.get_color('fg_secondary')
        
        try:
            self.search_btn.configure(
                disabledforeground=disabled_fg,
                disabledbackground=disabled_bg
            )
        except:
            pass


    def load_artwork(self, image_url):
        try:
            if image_url:
                response = requests.get(image_url)
                image = Image.open(BytesIO(response.content))
            else:
                ## GET PLACEHOLDER IMAGE
                image = Image.open("./images/artwork.png")  
            
            processed_image = self.theme_manager.apply_image_effect(image)
            photo = ImageTk.PhotoImage(processed_image)
            self.artwork_label.configure(image=photo)
            self.artwork_label.image = photo
            
            
        except Exception as e:
            ## PLACEHOLDER IMAGE // DISPLAYS IN PLACE OF ALBUM ARTWORK
            try:
                placeholder_image = Image.open("./images/artwork.png")
                processed_placeholder = self.theme_manager.apply_image_effect()
                self.artwork_image = ImageTk.PhotoImage(processed_placeholder)
                self.artwork_label.config(image=self.artwork_image, text="")
            except Exception as placeholder_error:
                self.artwork_label.config(image="", text="Artwork unavailable")
    
    def on_track_select(self, event):
        selection = self.results_listbox.curselection()
        if selection:
            selected_index = selection[0]
            if hasattr(self, 'current_track_uris') and selected_index < len(self.current_track_uris):
                track_uri = self.current_track_uris[selected_index]
                
                try:
                    self.sp.start_playback(uris=[track_uri])
                    self.status_label.config(text="   Loading track...   ", 
                                           fg=self.theme_manager.get_color('fg_secondary'))
                    
                    self.results_listbox.place_forget()
                
                    self.search_entry.delete(0, 'end')
                    self.check_search_entry()
                    
                    self.root.after(1000, self.update_current_track)
                    
                except Exception as e:
                    print(f"Error playing track: {e}")
                    self.status_label.config(text="  Playback error    ", 
                                           fg=self.theme_manager.get_color('warning_bg'))

    def update_current_track(self):
        try:
            current = self.sp.current_playback()
            if current and current['item']:
                track = current['item']
                track_name = track['name']
                artists = ', '.join([artist['name'] for artist in track['artists']])

                current_ms = current.get('progress_ms', 0)  # Use .get() with default
                total_ms = track['duration_ms']
                
                if total_ms > 0:
                    progress_percent = (current_ms / total_ms) * 100
                    self.progress_var.set(progress_percent)
                else:
                    self.progress_var.set(0)
                
                self.track_name.config(text=f"{track_name} by {artists}                  " *20)
        
                if track['album']['images']:
                    image_url = track['album']['images'][0]['url']
                else:
                    image_url = None

                threading.Thread(target=self.load_artwork, args=(image_url,), daemon=True).start()
                
                self.is_playing = current['is_playing']
                self.current_track = track
                
            else:
                self.track_name.config(text="                     No track currently available     "*1000)
                threading.Thread(target=self.load_artwork, args=(None,), daemon=True).start()
                self.is_playing = False
                self.current_track = None
                self.progress_var.set(0) 
                
        except Exception as e:
            print(f"Error updating track: {e}")
            threading.Thread(target=self.load_artwork, args=(None,), daemon=True).start()
            self.progress_var.set(0) 

    def monitor_playback(self):
        while self.is_playing:
            self.bg_label.after(0, self.update_current_track)
            time.sleep(1)         

    def toggle_playback(self):
        try:
            current = self.sp.current_playback()
            if current:
                if current['is_playing']:
                    self.sp.pause_playback()
                    self.status_label.config(text="       Paused        ", 
                                           fg=self.theme_manager.get_color('fg_secondary'))
                else:
                    self.sp.start_playback()
                    self.status_label.config(text="       Playing       ", 
                                           fg=self.theme_manager.get_color('success_bg'))
            else:
                self.status_label.config(text="   No active device  ", 
                                       fg=self.theme_manager.get_color('warning_bg'))
        except Exception as e:
            messagebox.showerror("Playback Error", f"Error controlling playback: {str(e)}")
    
    def next_track(self):
        try:
            self.sp.next_track()
            self.status_label.config(text="      Skipped>>      ", 
                                   fg=self.theme_manager.get_color('fg_secondary'))
            time.sleep(0.1)  
            self.update_current_track()
        except Exception as e:
            messagebox.showerror("Skip Error", f"Error skipping track:\n No Active Device 😞")
    
    def previous_track(self):
        try:
            self.sp.previous_track()
            self.status_label.config(text="      <<Skipped      ", 
                                   fg=self.theme_manager.get_color('fg_secondary'))
            time.sleep(0.1)  
            self.update_current_track()
        except Exception as e:
            messagebox.showerror("Skip Error✖", f"Error going to previous track: {str(e)}")

    
    
    def truncate_text(self, text, max_length=38):
        if len(text) <= max_length:
            return text
        
        truncated = text[:max_length]
        last_space = truncated.rfind(' ')
        
        if last_space == -1:
            return ""
        
        return text[:last_space]

    def search_and_play(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("Search Error✖", "Please enter a search term🥺")
            return

        try:
            results = self.sp.search(q=query, type='track', limit=50)
            if results['tracks']['items']:
                #### RETRIEVES FIRST 45 TRACKS
                items = results['tracks']['items'][:45]  
                
                self.results_listbox.delete(0, "end")
                
                track_strings = []
                track_uris = []
                
                for i, item in enumerate(items):
                    full_text = f" {item['name']} - {item['artists'][0]['name']}"
                    truncated_text = self.truncate_text(full_text, 38)
                    track_strings.append(truncated_text)
                    track_uris.append(item['uri'])
                    
                    self.results_listbox.insert("end", truncated_text)
                
                self.theme_manager.apply_listbox_item_colors(self.results_listbox)
                
                self.current_track_uris = track_uris
                self.results_listbox.place(x=8, y=60)
                    
            else:
                self.results_listbox.delete(0, "end")
                self.results_listbox.insert("end", "No tracks found")
                
        except Exception as e:
            print(f"Error searching for tracks: {e}")
            self.results_listbox.delete(0, "end")
            self.results_listbox.insert("end", "Search error occurred")

    def on_listbox_hover(self, event):
        ## HOVER SETUP FOR LISTBOX ITEMS
        index = self.results_listbox.nearest(event.y)
        if self.results_listbox.size() > 0 and 0 <= index < self.results_listbox.size():
            if hasattr(self, 'last_hover_index') and self.last_hover_index is not None:
                self.results_listbox.selection_clear(self.last_hover_index)
            
            self.results_listbox.selection_clear(0, 'end') 
            self.results_listbox.selection_set(index)

    def on_listbox_leave(self, event):
        self.results_listbox.selection_clear(0, 'end')
        self.last_hover_index = None
        
    def start_update_loop(self):
        self.update_current_track()
        ## UPDATES EVERY SECOND
        self.root.after(1000, self.start_update_loop) 
    
    def run(self):
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("Application closed")

if __name__ == "__main__":
    app = SpotifyController()
    app.run()  

