import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
import speech_recognition as sr
from googletrans import Translator
import pyttsx3
import threading
import langdetect
import sounddevice as sd
import soundfile as sf
import numpy as np
import io
import warnings
warnings.filterwarnings('ignore')

class TamilEnglishVoiceAssistant(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tamil-English AI Voice Translator Assistant")
        self.geometry("900x700")
        self.resizable(True, True)
        self.frames = {}
        self.voice = "male"  # default voice
        self.listening = False
        self.recognizer = sr.Recognizer()
        self.translator = Translator()
        self.engine = pyttsx3.init()
        # Set up voices
        voices = self.engine.getProperty('voices')
        self.male_voice = voices[0].id if voices else None
        self.female_voice = voices[1].id if len(voices) > 1 else None
        
        # Modern color scheme
        self.primary_color = "#1e3c72"  # Deep blue
        self.secondary_color = "#2a5298"  # Medium blue
        self.accent_color = "#00d4ff"  # Cyan accent
        self.bg_color = "#0f1c2e"  # Dark background
        self.text_color = "#ffffff"  # White text
        self.input_bg = "#1a2a3a"  # Input field background
        self.success_color = "#00d084"  # Success green
        
        self.configure(bg=self.bg_color)
        self.show_login()

    def show_login(self):
        """Display the modern login page."""
        # Clear previous frames
        for frame in self.frames.values():
            frame.pack_forget()
        
        frame = tk.Frame(self, bg=self.bg_color)
        self.frames["login"] = frame
        
        # Create a container for the login form
        container = tk.Frame(frame, bg=self.bg_color)
        container.pack(expand=True, fill=tk.BOTH, padx=50)
        
        # Logo/Title area
        title_frame = tk.Frame(container, bg=self.bg_color)
        title_frame.pack(pady=30)
        
        title = tk.Label(title_frame, text="LOGIN", font=("Segoe UI", 32, "bold"), 
                         fg=self.text_color, bg=self.bg_color)
        title.pack()
        
        subtitle = tk.Label(title_frame, text="AI Voice Translator Assistant", 
                           font=("Segoe UI", 11), fg=self.accent_color, bg=self.bg_color)
        subtitle.pack()
        
        # Form frame
        form_frame = tk.Frame(container, bg=self.primary_color, relief=tk.FLAT, 
                             highlightthickness=0)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        form_frame.configure(bd=2)
        
        # Email field
        email_label = tk.Label(form_frame, text="Email", font=("Segoe UI", 10, "bold"), 
                              fg=self.text_color, bg=self.primary_color)
        email_label.pack(anchor="w", padx=25, pady=(25, 8))
        
        self.username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), 
                                       bg=self.input_bg, fg=self.text_color, 
                                       relief=tk.FLAT, bd=0, insertbackground=self.accent_color)
        self.username_entry.pack(fill=tk.X, padx=25, pady=(0, 15), ipady=8)
        
        # Password field
        password_label = tk.Label(form_frame, text="Password", font=("Segoe UI", 10, "bold"), 
                                 fg=self.text_color, bg=self.primary_color)
        password_label.pack(anchor="w", padx=25, pady=(0, 8))
        
        self.password_entry = tk.Entry(form_frame, show="●", font=("Segoe UI", 11), 
                                       bg=self.input_bg, fg=self.text_color, 
                                       relief=tk.FLAT, bd=0, insertbackground=self.accent_color)
        self.password_entry.pack(fill=tk.X, padx=25, pady=(0, 15), ipady=8)
        
        # Remember me checkbox
        self.remember_var = tk.BooleanVar()
        remember_check = tk.Checkbutton(form_frame, text="Remember Me", 
                                       variable=self.remember_var, 
                                       font=("Segoe UI", 9), fg=self.text_color, 
                                       bg=self.primary_color, selectcolor=self.primary_color,
                                       activebackground=self.primary_color, 
                                       activeforeground=self.accent_color)
        remember_check.pack(anchor="w", padx=25, pady=(0, 20))
        
        # Login button
        login_btn = tk.Button(form_frame, text="LOGIN", command=self.login, 
                             font=("Segoe UI", 11, "bold"), bg=self.accent_color, 
                             fg=self.primary_color, relief=tk.FLAT, bd=0, 
                             cursor="hand2", activebackground="#00a8cc", 
                             activeforeground=self.primary_color)
        login_btn.pack(fill=tk.X, padx=25, pady=(0, 20), ipady=10)
        
        # Register link
        register_frame = tk.Frame(form_frame, bg=self.primary_color)
        register_frame.pack(fill=tk.X, padx=25, pady=(0, 25))
        
        register_label = tk.Label(register_frame, text="Don't have an Account? ", 
                                 font=("Segoe UI", 9), fg=self.text_color, 
                                 bg=self.primary_color)
        register_label.pack(side=tk.LEFT)
        
        register_link = tk.Label(register_frame, text="Register", font=("Segoe UI", 9, "underline"), 
                                fg=self.accent_color, bg=self.primary_color, cursor="hand2")
        register_link.pack(side=tk.LEFT)
        
        frame.pack(expand=True, fill=tk.BOTH)

    def login(self):
        """Handle login validation."""
        username = self.username_entry.get()
        password = self.password_entry.get()
        if username == "admin" and password == "password":
            self.frames["login"].pack_forget()
            self.show_settings()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    def show_settings(self):
        """Display the modern settings page for voice selection."""
        for frame in self.frames.values():
            frame.pack_forget()
        
        frame = tk.Frame(self, bg=self.bg_color)
        self.frames["settings"] = frame
        
        # Header
        header = tk.Frame(frame, bg=self.primary_color, height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_title = tk.Label(header, text="Select Voice Assistant", 
                               font=("Segoe UI", 24, "bold"), fg=self.text_color, 
                               bg=self.primary_color)
        header_title.pack(pady=20)
        
        # Content area
        content = tk.Frame(frame, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        self.voice_var = tk.StringVar(value=self.voice)
        
        # Male voice option
        male_frame = tk.Frame(content, bg=self.secondary_color, relief=tk.FLAT)
        male_frame.pack(fill=tk.X, pady=15, ipady=15)
        
        male_radio = tk.Radiobutton(male_frame, text="Male Voice", variable=self.voice_var, 
                                   value="male", font=("Segoe UI", 12), fg=self.text_color, 
                                   bg=self.secondary_color, selectcolor=self.secondary_color,
                                   activebackground=self.secondary_color, 
                                   activeforeground=self.accent_color, cursor="hand2")
        male_radio.pack(anchor="w", padx=20, pady=5)
        
        male_desc = tk.Label(male_frame, text="Deep and professional voice tone", 
                            font=("Segoe UI", 9), fg="#b0b8c1", bg=self.secondary_color)
        male_desc.pack(anchor="w", padx=40)
        
        # Female voice option
        female_frame = tk.Frame(content, bg=self.secondary_color, relief=tk.FLAT)
        female_frame.pack(fill=tk.X, pady=15, ipady=15)
        
        female_radio = tk.Radiobutton(female_frame, text="Female Voice", variable=self.voice_var, 
                                     value="female", font=("Segoe UI", 12), fg=self.text_color, 
                                     bg=self.secondary_color, selectcolor=self.secondary_color,
                                     activebackground=self.secondary_color, 
                                     activeforeground=self.accent_color, cursor="hand2")
        female_radio.pack(anchor="w", padx=20, pady=5)
        
        female_desc = tk.Label(female_frame, text="Calm and friendly voice tone", 
                              font=("Segoe UI", 9), fg="#b0b8c1", bg=self.secondary_color)
        female_desc.pack(anchor="w", padx=40)
        
        # Buttons
        button_frame = tk.Frame(content, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=40)
        
        save_btn = tk.Button(button_frame, text="Continue", command=self.save_settings, 
                            font=("Segoe UI", 11, "bold"), bg=self.accent_color, 
                            fg=self.primary_color, relief=tk.FLAT, bd=0, 
                            cursor="hand2", activebackground="#00a8cc", padx=40)
        save_btn.pack(side=tk.LEFT, padx=10)
        
        back_btn = tk.Button(button_frame, text="Back", command=self.show_login, 
                            font=("Segoe UI", 11), bg=self.secondary_color, 
                            fg=self.text_color, relief=tk.FLAT, bd=0, 
                            cursor="hand2", activebackground=self.primary_color, padx=40)
        back_btn.pack(side=tk.LEFT, padx=10)
        
        frame.pack(expand=True, fill=tk.BOTH)

    def save_settings(self):
        """Save the selected voice and proceed to main page."""
        self.voice = self.voice_var.get()
        self.frames["settings"].pack_forget()
        self.show_main()

    def show_main(self):
        """Display the modern main assistant page."""
        for frame in self.frames.values():
            frame.pack_forget()
        
        frame = tk.Frame(self, bg=self.bg_color)
        self.frames["main"] = frame
        
        # Header
        header = tk.Frame(frame, bg=self.primary_color, height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        header_title = tk.Label(header, text="Tamil-English AI Voice Translator", 
                               font=("Segoe UI", 20, "bold"), fg=self.accent_color, 
                               bg=self.primary_color)
        header_title.pack(pady=15)
        
        # Status bar
        status_frame = tk.Frame(frame, bg=self.secondary_color, height=50)
        status_frame.pack(fill=tk.X)
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(status_frame, text="● Status: Ready", 
                                    font=("Segoe UI", 10), fg=self.success_color, 
                                    bg=self.secondary_color)
        self.status_label.pack(pady=12)
        
        # Main content
        content = tk.Frame(frame, bg=self.bg_color)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Microphone control button
        button_frame = tk.Frame(content, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.mic_button = tk.Button(button_frame, text="🎤 Start Listening", 
                                    command=self.toggle_mic, font=("Segoe UI", 11, "bold"), 
                                    bg=self.accent_color, fg=self.primary_color, 
                                    relief=tk.FLAT, bd=0, cursor="hand2", 
                                    activebackground="#00a8cc", padx=30, pady=10)
        self.mic_button.pack(side=tk.LEFT, padx=10)
        
        settings_btn = tk.Button(button_frame, text="⚙️ Settings", command=self.show_settings, 
                                font=("Segoe UI", 10), bg=self.secondary_color, 
                                fg=self.text_color, relief=tk.FLAT, bd=0, 
                                cursor="hand2", activebackground=self.primary_color, padx=20)
        settings_btn.pack(side=tk.LEFT, padx=10)
        
        logout_btn = tk.Button(button_frame, text="🚪 Logout", command=self.show_login, 
                              font=("Segoe UI", 10), bg=self.secondary_color, 
                              fg=self.text_color, relief=tk.FLAT, bd=0, 
                              cursor="hand2", activebackground=self.primary_color, padx=20)
        logout_btn.pack(side=tk.RIGHT, padx=10)
        
        # Text areas container
        text_container = tk.Frame(content, bg=self.bg_color)
        text_container.pack(fill=tk.BOTH, expand=True)
        
        # Spoken text section
        spoken_label = tk.Label(text_container, text="Spoken Text (Your Input)", 
                               font=("Segoe UI", 10, "bold"), fg=self.accent_color, 
                               bg=self.bg_color)
        spoken_label.pack(anchor="w", pady=(10, 5))
        
        self.spoken_text_area = tk.Text(text_container, height=10, wrap=tk.WORD, 
                                        font=("Segoe UI", 10), bg=self.input_bg, 
                                        fg=self.text_color, relief=tk.FLAT, bd=1, 
                                        insertbackground=self.accent_color)
        scrollbar1 = tk.Scrollbar(text_container, command=self.spoken_text_area.yview, 
                                 bg=self.secondary_color, troughcolor=self.bg_color)
        self.spoken_text_area.config(yscrollcommand=scrollbar1.set)
        self.spoken_text_area.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Translated text section
        translated_label = tk.Label(text_container, text="Translated Text (AI Output)", 
                                   font=("Segoe UI", 10, "bold"), fg=self.accent_color, 
                                   bg=self.bg_color)
        translated_label.pack(anchor="w", pady=(10, 5))
        
        self.translated_text_area = tk.Text(text_container, height=10, wrap=tk.WORD, 
                                            font=("Segoe UI", 10), bg=self.input_bg, 
                                            fg=self.success_color, relief=tk.FLAT, bd=1, 
                                            insertbackground=self.accent_color)
        scrollbar2 = tk.Scrollbar(text_container, command=self.translated_text_area.yview, 
                                 bg=self.secondary_color, troughcolor=self.bg_color)
        self.translated_text_area.config(yscrollcommand=scrollbar2.set)
        self.translated_text_area.pack(fill=tk.BOTH, expand=True)
        
        frame.pack(expand=True, fill=tk.BOTH)

    def toggle_mic(self):
        """Toggle microphone listening state."""
        if self.listening:
            self.listening = False
            self.mic_button.config(text="🎤 Start Listening", bg=self.accent_color)
            self.status_label.config(text="● Status: Ready", fg=self.success_color)
        else:
            self.listening = True
            self.mic_button.config(text="⏹️ Stop Listening", bg="#ff6b6b")
            self.status_label.config(text="● Status: Listening...", fg="#ffb700")
            threading.Thread(target=self.listen_and_process).start()

    def listen_and_process(self):
        """Continuously listen for speech and process it using sounddevice."""
        try:
            CHUNK = 2048
            RATE = 16000
            
            self.status_label.config(text="● Status: Recording...", fg="#ffb700")
            self.spoken_text_area.insert(tk.END, "🎙️ Recording audio...\n")
            self.spoken_text_area.see(tk.END)
            
            while self.listening:
                try:
                    # Record audio using sounddevice
                    duration = 5  # seconds
                    audio_data = sd.rec(int(RATE * duration), samplerate=RATE, channels=1, dtype=np.float32)
                    sd.wait()
                    
                    # Convert to bytes for speech recognition
                    audio_bytes = (audio_data * 32767).astype(np.int16).tobytes()
                    audio = sr.AudioData(audio_bytes, RATE, 2)
                    
                    # Try to recognize in English first
                    try:
                        text = self.recognizer.recognize_google(audio, language='en-US')
                        detected_lang = 'en'
                    except sr.UnknownValueError:
                        # If not English, try Tamil
                        try:
                            text = self.recognizer.recognize_google(audio, language='ta-IN')
                            detected_lang = 'ta'
                        except sr.UnknownValueError:
                            self.spoken_text_area.insert(tk.END, "⚠️ No speech detected, retrying...\n")
                            self.spoken_text_area.see(tk.END)
                            continue  # No speech detected
                    
                    # Display spoken text
                    lang_label = "🇬🇧 [EN]:" if detected_lang == 'en' else "🇮🇳 [TA]:"
                    self.spoken_text_area.insert(tk.END, f"{lang_label} {text}\n")
                    self.spoken_text_area.see(tk.END)
                    
                    # Translate
                    if detected_lang == 'ta':
                        translated = self.translator.translate(text, src='ta', dest='en').text
                        self.translated_text_area.insert(tk.END, f"🇬🇧 [EN]: {translated}\n")
                        self.translated_text_area.see(tk.END)
                        self.speak(translated, 'en')
                    elif detected_lang == 'en':
                        translated = self.translator.translate(text, src='en', dest='ta').text
                        self.translated_text_area.insert(tk.END, f"🇮🇳 [TA]: {translated}\n")
                        self.translated_text_area.see(tk.END)
                        self.speak(translated, 'ta')
                except sr.WaitTimeoutError:
                    continue
                except sr.RequestError as e:
                    self.spoken_text_area.insert(tk.END, f"❌ API error: {e}\n")
                    self.spoken_text_area.see(tk.END)
                    continue
                except Exception as e:
                    self.spoken_text_area.insert(tk.END, f"❌ Error: {str(e)}\n")
                    self.spoken_text_area.see(tk.END)
                    continue
        except Exception as e:
            self.status_label.config(text=f"● Status: Error", fg="#ff6b6b")
            messagebox.showerror("Audio Error", f"Error accessing audio: {str(e)}\n\nMake sure your microphone is connected and properly configured.")

    def speak(self, text, lang):
        """Convert text to speech using selected voice."""
        if self.voice == "male" and self.male_voice:
            self.engine.setProperty('voice', self.male_voice)
        elif self.voice == "female" and self.female_voice:
            self.engine.setProperty('voice', self.female_voice)
        self.engine.say(text)
        self.engine.runAndWait()

if __name__ == "__main__":
    app = TamilEnglishVoiceAssistant()
    app.mainloop()
