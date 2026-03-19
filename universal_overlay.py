"""
UNIVERSAL STREAMING OVERLAY
===========================
Funktioniert mit JEDEM Spiel (Fortnite, CS:GO, Valorant, etc.)
Unterstützt ALLE Plattformen: Twitch, YouTube, Kick, TikTok
Multiple Spendenoptionen: PayPal + Bitcoin
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import webbrowser
from datetime import datetime
import json
import os
import socket
import base64
import requests
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# ===== FIXE SPENDEN INFORMATIONEN (NICHT ÄNDERBAR!) =====
DONATIONS = {
    'paypal': {
        'url': 'https://www.paypal.com/paypalme/stornorueck',
        'text': '💰 PayPal Spenden',
        'color': '#FFD700',
        'hover': '#FFC000',
        'icon': '💸'
    },
    'bitcoin': {
        'address': '34CcpjcvMiGmkwVTXtyrmAhCbBY2rMXBQV',
        'text': '₿ Bitcoin Spenden',
        'color': '#F7931A',
        'hover': '#E67E22',
        'icon': '₿'
    }
}
# ======================================================

class PlatformManager:
    """Verwaltet verschiedene Streaming-Plattformen"""
    
    PLATFORMS = {
        'twitch': {
            'name': 'Twitch',
            'irc_server': 'irc.chat.twitch.tv',
            'port': 6667,
            'url_pattern': 'https://www.twitch.tv/{}',
            'color': '#9146FF'
        },
        'youtube': {
            'name': 'YouTube',
            'chat_api': 'youtube',
            'url_pattern': 'https://www.youtube.com/@{}/live',
            'color': '#FF0000'
        },
        'kick': {
            'name': 'Kick',
            'url_pattern': 'https://kick.com/{}',
            'color': '#53FC18'
        },
        'tiktok': {
            'name': 'TikTok',
            'url_pattern': 'https://www.tiktok.com/@{}/live',
            'color': '#000000'
        }
    }
    
    def __init__(self):
        self.current_platform = 'twitch'
    
    def get_platforms(self):
        return list(self.PLATFORMS.keys())
    
    def get_platform_name(self, platform):
        return self.PLATFORMS[platform]['name']
    
    def get_platform_color(self, platform):
        return self.PLATFORMS[platform]['color']
    
    def get_chat_connection(self, platform, channel):
        """Gibt Chat-Verbindungsmethode zurück"""
        if platform == 'twitch':
            return self.connect_twitch(channel)
        else:
            # Für andere Plattformen: Browser-Ansicht
            return self.get_browser_url(platform, channel)
    
    def connect_twitch(self, channel):
        """Twitch IRC Verbindung"""
        try:
            sock = socket.socket()
            sock.connect(('irc.chat.twitch.tv', 6667))
            sock.send("PASS anonymous\r\n".encode('utf-8'))
            sock.send("NICK justinfan12345\r\n".encode('utf-8'))
            sock.send(f"JOIN #{channel}\r\n".encode('utf-8'))
            return sock
        except:
            return None
    
    def get_browser_url(self, platform, channel):
        """Gibt Browser-URL für Plattform-Chat zurück"""
        base_url = self.PLATFORMS[platform]['url_pattern']
        return base_url.format(channel)

class ConfigEncryption:
    """Verschlüsselt die Konfigurationsdaten"""
    
    def __init__(self, password=None):
        self.salt = b'universal_overlay_salt_2024'
        if password:
            self.set_password(password)
    
    def set_password(self, password):
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        self.cipher = Fernet(key)
        return True
    
    def encrypt(self, data):
        json_str = json.dumps(data)
        encrypted = self.cipher.encrypt(json_str.encode())
        return encrypted.decode()
    
    def decrypt(self, encrypted_data):
        try:
            decrypted = self.cipher.decrypt(encrypted_data.encode())
            return json.loads(decrypted.decode())
        except:
            return None

class LanguageManager:
    """Mehrsprachige Unterstützung"""
    
    LANGUAGES = {
        'de': {
            'name': 'Deutsch',
            'window_title': 'Universal Streaming Overlay',
            'move_hint': '⣿⣿⣿  Ziehen zum Verschieben  ⣿⣿⣿',
            'connected': 'Verbunden',
            'connecting': 'Verbinde...',
            'error': 'Fehler',
            'hide': '🔽 Ausblenden',
            'show': '🔼 Einblenden',
            'clear': '🗑️ Leeren',
            'settings': '⚙️ Einstellungen',
            'opacity': 'Transparenz',
            'platform': 'Plattform',
            'channel': 'Kanal',
            'system_start': '🎮 Universal Overlay gestartet!',
            'system_move': 'Ziehen mit Maus zum Verschieben',
            'system_donate_paypal': 'Danke für PayPal Spende! 💝',
            'system_donate_bitcoin': 'Danke für Bitcoin Spende! ₿',
            'system_clear': '🧹 Chat geleert',
            'system_connected': '✅ Verbunden mit {platform}: {channel}',
            'language': 'Sprache',
            'save': 'Speichern',
            'cancel': 'Abbrechen',
            'enter_password': 'Passwort eingeben:',
            'set_password': 'Neues Passwort festlegen:',
            'confirm_password': 'Passwort bestätigen:',
            'wrong_password': '❌ Falsches Passwort!',
            'password_mismatch': '❌ Passwörter stimmen nicht überein!',
            'settings_saved': '✅ Einstellungen gespeichert!',
            'first_time': '🔐 Erste Einrichtung - Bitte Passwort festlegen:',
            'chat_settings': 'Chat Einstellungen',
            'timestamps': 'Zeitstempel anzeigen',
            'max_messages': 'Maximale Nachrichten',
            'password_info': '🔒 Einstellungen sind passwortgeschützt',
            'select_platform': 'Plattform auswählen:',
            'enter_channel': 'Kanalname eingeben:',
            'copy_bitcoin': '📋 Bitcoin Adresse kopieren'
        },
        'en': {
            'name': 'English',
            'window_title': 'Universal Streaming Overlay',
            'move_hint': '⣿⣿⣿  Drag to move  ⣿⣿⣿',
            'connected': 'Connected',
            'connecting': 'Connecting...',
            'error': 'Error',
            'hide': '🔽 Hide',
            'show': '🔼 Show',
            'clear': '🗑️ Clear',
            'settings': '⚙️ Settings',
            'opacity': 'Opacity',
            'platform': 'Platform',
            'channel': 'Channel',
            'system_start': '🎮 Universal Overlay started!',
            'system_move': 'Drag with mouse to move',
            'system_donate_paypal': 'Thanks for PayPal donation! 💝',
            'system_donate_bitcoin': 'Thanks for Bitcoin donation! ₿',
            'system_clear': '🧹 Chat cleared',
            'system_connected': '✅ Connected to {platform}: {channel}',
            'language': 'Language',
            'save': 'Save',
            'cancel': 'Cancel',
            'enter_password': 'Enter password:',
            'set_password': 'Set new password:',
            'confirm_password': 'Confirm password:',
            'wrong_password': '❌ Wrong password!',
            'password_mismatch': '❌ Passwords do not match!',
            'settings_saved': '✅ Settings saved!',
            'first_time': '🔐 First setup - Please set a password:',
            'chat_settings': 'Chat Settings',
            'timestamps': 'Show timestamps',
            'max_messages': 'Max messages',
            'password_info': '🔒 Settings are password protected',
            'select_platform': 'Select platform:',
            'enter_channel': 'Enter channel name:',
            'copy_bitcoin': '📋 Copy Bitcoin address'
        }
    }
    
    def __init__(self, language='de'):
        self.current_language = language
    
    def get(self, key, **kwargs):
        if key in self.LANGUAGES[self.current_language]:
            text = self.LANGUAGES[self.current_language][key]
            for k, v in kwargs.items():
                text = text.replace('{' + k + '}', str(v))
            return text
        return key

class UniversalOverlay:
    def __init__(self):
        self.running = True
        self.visible = True
        self.dragging = False
        self.current_platform = 'twitch'
        self.channel_name = ''
        self.config_encryption = ConfigEncryption()
        self.platform_manager = PlatformManager()
        
        # Sprache
        self.lang_manager = LanguageManager('de')
        
        # Standard-Config
        self.config = {
            'opacity': 0.85,
            'width': 450,
            'height': 650,
            'x_position': 50,
            'y_position': 100,
            'language': 'de',
            'show_timestamps': True,
            'max_messages': 100,
            'last_platform': 'twitch',
            'last_channel': ''
        }
        
        # Config laden
        self.config_file = "overlay_config.dat"
        self.load_encrypted_config()
        
        # Hauptfenster
        self.root = tk.Tk()
        self.root.title(self.lang_manager.get('window_title'))
        
        # Setup
        self.setup_window()
        self.create_ui()
        self.setup_hotkeys()
        
    def load_encrypted_config(self):
        """Lädt Config"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    encrypted_data = f.read()
                print("🔐 Config gefunden")
            except:
                pass
    
    def decrypt_config_with_password(self, password):
        """Entschlüsselt Config"""
        self.config_encryption.set_password(password)
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                encrypted_data = f.read()
            
            decrypted = self.config_encryption.decrypt(encrypted_data)
            if decrypted:
                for key in self.config:
                    if key in decrypted:
                        self.config[key] = decrypted[key]
                
                self.lang_manager.current_language = self.config['language']
                self.current_platform = self.config.get('last_platform', 'twitch')
                self.channel_name = self.config.get('last_channel', '')
                return True
        except:
            pass
        return False
    
    def save_encrypted_config(self, password):
        """Speichert Config"""
        try:
            self.config['x_position'] = self.root.winfo_x()
            self.config['y_position'] = self.root.winfo_y()
            self.config['language'] = self.lang_manager.current_language
            self.config['last_platform'] = self.current_platform
            self.config['last_channel'] = self.channel_name
            
            self.config_encryption.set_password(password)
            encrypted = self.config_encryption.encrypt(self.config)
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                f.write(encrypted)
            
            return True
        except:
            return False
    
    def setup_window(self):
        """Fenstereinstellungen"""
        self.root.attributes('-alpha', self.config['opacity'])
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)
        
        self.root.geometry(
            f"{self.config['width']}x{self.config['height']}+"
            f"{self.config['x_position']}+{self.config['y_position']}"
        )
        
        self.root.configure(bg='#000000')
        
        # Move-Events
        self.root.bind('<Button-1>', self.start_move)
        self.root.bind('<B1-Motion>', self.on_move)
        self.root.bind('<ButtonRelease-1>', self.stop_move)
    
    def start_move(self, event):
        self.dragging = True
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        self.root.config(cursor='fleur')
    
    def on_move(self, event):
        if self.dragging:
            x = self.root.winfo_x() + event.x - self.drag_start_x
            y = self.root.winfo_y() + event.y - self.drag_start_y
            self.root.geometry(f"+{x}+{y}")
    
    def stop_move(self, event):
        if self.dragging:
            self.dragging = False
            self.root.config(cursor='')
    
    def create_ui(self):
        """Erstellt UI"""
        main_frame = tk.Frame(self.root, bg='#1a1a1a', bd=1, relief=tk.SOLID)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        
        # Header
        header_frame = tk.Frame(main_frame, bg='#2d2d2d', height=30)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        self.move_label = tk.Label(
            header_frame,
            text=self.lang_manager.get('move_hint'),
            fg='#666666',
            bg='#2d2d2d',
            font=('Arial', 8)
        )
        self.move_label.pack(side=tk.LEFT, padx=10)
        
        # Plattform-Anzeige
        self.platform_label = tk.Label(
            header_frame,
            text=f"🎮 {self.current_platform.upper()}",
            fg=self.platform_manager.get_platform_color(self.current_platform),
            bg='#2d2d2d',
            font=('Arial', 10, 'bold')
        )
        self.platform_label.pack(side=tk.LEFT, padx=10)
        
        # Opacity
        opacity_frame = tk.Frame(header_frame, bg='#2d2d2d')
        opacity_frame.pack(side=tk.RIGHT, padx=5)
        
        tk.Label(opacity_frame, text="🔆", fg='white', bg='#2d2d2d').pack(side=tk.LEFT)
        
        self.opacity_scale = tk.Scale(
            opacity_frame,
            from_=0.3, to=1.0,
            resolution=0.05,
            orient=tk.HORIZONTAL,
            length=80,
            bg='#2d2d2d',
            fg='white',
            highlightthickness=0,
            command=self.change_opacity
        )
        self.opacity_scale.set(self.config['opacity'])
        self.opacity_scale.pack(side=tk.LEFT)
        
        # Chat area
        chat_frame = tk.Frame(main_frame, bg='#0a0a0a')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        self.chat_display = tk.Text(
            chat_frame,
            wrap=tk.WORD,
            bg='#0a0a0a',
            fg='#ffffff',
            font=('Consolas', 10),
            highlightthickness=0,
            borderwidth=0
        )
        self.chat_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(chat_frame, bg='#333333', width=8)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.chat_display.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.chat_display.yview)
        
        # Tags
        self.chat_display.tag_config('time', foreground='#666666', font=('Consolas', 8))
        self.chat_display.tag_config('username', foreground='#9146FF', font=('Consolas', 10, 'bold'))
        self.chat_display.tag_config('system', foreground='#FFA500', font=('Consolas', 9, 'italic'))
        
        # Footer
        footer_frame = tk.Frame(main_frame, bg='#2d2d2d', height=40)
        footer_frame.pack(fill=tk.X)
        footer_frame.pack_propagate(False)
        
        # Donation Buttons
        buttons_frame = tk.Frame(footer_frame, bg='#2d2d2d')
        buttons_frame.pack(side=tk.LEFT, padx=5)
        
        # PayPal Button
        self.paypal_btn = tk.Button(
            buttons_frame,
            text=DONATIONS['paypal']['text'],
            bg=DONATIONS['paypal']['color'],
            fg='#000000',
            font=('Arial', 8, 'bold'),
            relief=tk.RAISED,
            bd=1,
            cursor='hand2',
            command=lambda: self.open_donation('paypal')
        )
        self.paypal_btn.pack(side=tk.LEFT, padx=2)
        self.paypal_btn.bind('<Enter>', lambda e: self.paypal_btn.config(bg=DONATIONS['paypal']['hover']))
        self.paypal_btn.bind('<Leave>', lambda e: self.paypal_btn.config(bg=DONATIONS['paypal']['color']))
        
        # Bitcoin Button
        self.bitcoin_btn = tk.Button(
            buttons_frame,
            text=DONATIONS['bitcoin']['text'],
            bg=DONATIONS['bitcoin']['color'],
            fg='#000000',
            font=('Arial', 8, 'bold'),
            relief=tk.RAISED,
            bd=1,
            cursor='hand2',
            command=self.show_bitcoin_address
        )
        self.bitcoin_btn.pack(side=tk.LEFT, padx=2)
        self.bitcoin_btn.bind('<Enter>', lambda e: self.bitcoin_btn.config(bg=DONATIONS['bitcoin']['hover']))
        self.bitcoin_btn.bind('<Leave>', lambda e: self.bitcoin_btn.config(bg=DONATIONS['bitcoin']['color']))
        
        # Control buttons
        controls_frame = tk.Frame(footer_frame, bg='#2d2d2d')
        controls_frame.pack(side=tk.RIGHT, padx=5)
        
        self.settings_btn = tk.Button(
            controls_frame,
            text=self.lang_manager.get('settings'),
            bg='#333333',
            fg='white',
            font=('Arial', 8),
            relief=tk.FLAT,
            command=self.show_settings
        )
        self.settings_btn.pack(side=tk.LEFT, padx=2)
        
        self.clear_btn = tk.Button(
            controls_frame,
            text=self.lang_manager.get('clear'),
            bg='#333333',
            fg='white',
            font=('Arial', 8),
            relief=tk.FLAT,
            command=self.clear_chat
        )
        self.clear_btn.pack(side=tk.LEFT, padx=2)
        
        self.hide_btn = tk.Button(
            controls_frame,
            text=self.lang_manager.get('hide'),
            bg='#333333',
            fg='white',
            font=('Arial', 8),
            relief=tk.FLAT,
            command=self.toggle_overlay
        )
        self.hide_btn.pack(side=tk.LEFT, padx=2)
        
        # Status
        self.status_label = tk.Label(
            footer_frame,
            text=f"🟡 {self.lang_manager.get('connecting')}",
            fg='yellow',
            bg='#2d2d2d',
            font=('Consolas', 8)
        )
        self.status_label.pack(side=tk.RIGHT, padx=10)
        
        # Welcome
        self.display_system_message(self.lang_manager.get('system_start'))
        self.display_system_message(self.lang_manager.get('system_move'))
        
        # Wenn Channel vorhanden, verbinden
        if self.channel_name:
            self.connect_to_platform()
    
    def show_bitcoin_address(self):
        """Zeigt Bitcoin Adresse"""
        address = DONATIONS['bitcoin']['address']
        
        # Kopieren in Zwischenablage
        self.root.clipboard_clear()
        self.root.clipboard_append(address)
        
        self.display_system_message(f"₿ Bitcoin Adresse kopiert: {address[:10]}...")
        messagebox.showinfo("Bitcoin Adresse", 
                           f"Adresse wurde kopiert:\n{address}\n\nDanke für deine Unterstützung! ₿")
    
    def open_donation(self, donation_type):
        """Öffnet Spendenlink"""
        if donation_type == 'paypal':
            webbrowser.open(DONATIONS['paypal']['url'])
            self.display_system_message(self.lang_manager.get('system_donate_paypal'))
        elif donation_type == 'bitcoin':
            self.show_bitcoin_address()
    
    def show_settings(self):
        """Einstellungsdialog"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title(self.lang_manager.get('settings'))
        settings_window.geometry("450x500")
        settings_window.configure(bg='#2d2d2d')
        settings_window.transient(self.root)
        
        # Center
        settings_window.update_idletasks()
        x = (settings_window.winfo_screenwidth() // 2) - (450 // 2)
        y = (settings_window.winfo_screenheight() // 2) - (500 // 2)
        settings_window.geometry(f'+{x}+{y}')
        
        # Plattform Auswahl
        platform_frame = tk.Frame(settings_window, bg='#2d2d2d')
        platform_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(platform_frame, 
                text=self.lang_manager.get('select_platform'),
                fg='white', bg='#2d2d2d', font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        platform_var = tk.StringVar(value=self.current_platform)
        platform_combo = ttk.Combobox(platform_frame, textvariable=platform_var,
                                      values=self.platform_manager.get_platforms())
        platform_combo['state'] = 'readonly'
        platform_combo.pack(fill=tk.X, pady=5)
        
        # Channel Eingabe
        channel_frame = tk.Frame(settings_window, bg='#2d2d2d')
        channel_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(channel_frame,
                text=self.lang_manager.get('enter_channel'),
                fg='white', bg='#2d2d2d', font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        channel_entry = tk.Entry(channel_frame, width=40, bg='#3d3d3d', fg='white')
        channel_entry.insert(0, self.channel_name)
        channel_entry.pack(fill=tk.X, pady=5)
        
        # Sprachauswahl
        lang_frame = tk.Frame(settings_window, bg='#2d2d2d')
        lang_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(lang_frame, text=self.lang_manager.get('language') + ':',
                fg='white', bg='#2d2d2d', font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        language_var = tk.StringVar(value=self.lang_manager.current_language)
        lang_combo = ttk.Combobox(lang_frame, textvariable=language_var,
                                  values=list(LanguageManager.LANGUAGES.keys()))
        lang_combo['state'] = 'readonly'
        lang_combo.pack(fill=tk.X, pady=5)
        
        # Chat Einstellungen
        options_frame = tk.Frame(settings_window, bg='#2d2d2d')
        options_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(options_frame, text=self.lang_manager.get('chat_settings') + ':',
                fg='white', bg='#2d2d2d', font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        timestamps_var = tk.BooleanVar(value=self.config.get('show_timestamps', True))
        tk.Checkbutton(options_frame, 
                      text=self.lang_manager.get('timestamps'),
                      variable=timestamps_var, 
                      bg='#2d2d2d', fg='white',
                      selectcolor='#2d2d2d').pack(anchor=tk.W, pady=5)
        
        msg_frame = tk.Frame(options_frame, bg='#2d2d2d')
        msg_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(msg_frame, 
                text=self.lang_manager.get('max_messages') + ':',
                fg='white', bg='#2d2d2d').pack(side=tk.LEFT)
        
        messages_spin = tk.Spinbox(msg_frame, from_=50, to=500,
                                   width=10, bg='#3d3d3d', fg='white')
        messages_spin.delete(0, tk.END)
        messages_spin.insert(0, self.config.get('max_messages', 100))
        messages_spin.pack(side=tk.RIGHT)
        
        # Passwort Info
        tk.Label(settings_window, 
                text=self.lang_manager.get('password_info'),
                fg='#FFA500', bg='#2d2d2d', font=('Arial', 9)).pack(pady=10)
        
        def save_settings():
            if os.path.exists(self.config_file):
                self.show_password_dialog('enter', lambda p: 
                    self.save_with_password(p, platform_var.get(), 
                        channel_entry.get(), language_var.get(),
                        timestamps_var.get(), messages_spin.get(),
                        settings_window))
            else:
                self.show_password_dialog('first', lambda p: 
                    self.save_with_password(p, platform_var.get(),
                        channel_entry.get(), language_var.get(),
                        timestamps_var.get(), messages_spin.get(),
                        settings_window))
        
        # Buttons
        btn_frame = tk.Frame(settings_window, bg='#2d2d2d')
        btn_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=20)
        
        tk.Button(btn_frame, text=self.lang_manager.get('save'),
                 command=save_settings,
                 bg='#4CAF50', fg='white', width=15).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text=self.lang_manager.get('cancel'),
                 command=settings_window.destroy,
                 bg='#f44336', fg='white', width=15).pack(side=tk.RIGHT, padx=5)
    
    def show_password_dialog(self, mode='enter', callback=None):
        """Passwort Dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title(self.lang_manager.get('set_password' if mode == 'set' else 'enter_password'))
        dialog.geometry("350x200")
        dialog.configure(bg='#2d2d2d')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (350 // 2)
        y = (dialog.winfo_screenheight() // 2) - (200 // 2)
        dialog.geometry(f'+{x}+{y}')
        
        if mode == 'first':
            msg = self.lang_manager.get('first_time')
        elif mode == 'set':
            msg = self.lang_manager.get('set_password')
        else:
            msg = self.lang_manager.get('enter_password')
        
        tk.Label(dialog, text=msg,
                fg='white', bg='#2d2d2d', font=('Arial', 10, 'bold')).pack(pady=10)
        
        tk.Label(dialog, text="Passwort:", fg='#888', bg='#2d2d2d').pack()
        password1 = tk.Entry(dialog, show='*', width=30, bg='#3d3d3d', fg='white')
        password1.pack(pady=5)
        password1.focus()
        
        password2 = None
        if mode in ['set', 'first']:
            tk.Label(dialog, text=self.lang_manager.get('confirm_password'),
                    fg='#888', bg='#2d2d2d').pack()
            password2 = tk.Entry(dialog, show='*', width=30, bg='#3d3d3d', fg='white')
            password2.pack(pady=5)
        
        def on_ok():
            p1 = password1.get()
            p2 = password2.get() if password2 else p1
            
            if mode in ['set', 'first']:
                if p1 != p2:
                    messagebox.showerror(self.lang_manager.get('error'),
                                       self.lang_manager.get('password_mismatch'))
                    return
                if len(p1) < 4:
                    messagebox.showerror(self.lang_manager.get('error'),
                                       "Passwort muss mindestens 4 Zeichen lang sein!")
                    return
            
            dialog.destroy()
            if callback:
                callback(p1)
        
        def on_cancel():
            dialog.destroy()
            if callback:
                callback(None)
        
        btn_frame = tk.Frame(dialog, bg='#2d2d2d')
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text=self.lang_manager.get('save'),
                 command=on_ok, bg='#4CAF50', fg='white', width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text=self.lang_manager.get('cancel'),
                 command=on_cancel, bg='#f44336', fg='white', width=10).pack(side=tk.LEFT, padx=5)
    
    def save_with_password(self, password, platform, channel, language,
                          show_timestamps, max_messages, settings_window):
        """Speichert Einstellungen"""
        if not password:
            return
        
        self.config.update({
            'show_timestamps': show_timestamps,
            'max_messages': int(max_messages),
            'language': language
        })
        
        self.current_platform = platform
        self.channel_name = channel
        
        if self.save_encrypted_config(password):
            self.lang_manager.current_language = language
            messagebox.showinfo(self.lang_manager.get('settings'),
                              self.lang_manager.get('settings_saved'))
            settings_window.destroy()
            self.update_ui_language()
            self.connect_to_platform()
    
    def connect_to_platform(self):
        """Verbindet zur ausgewählten Plattform"""
        self.display_system_message(
            self.lang_manager.get('system_connected', 
                                 platform=self.current_platform.upper(),
                                 channel=self.channel_name))
        
        # Plattform-Farbe aktualisieren
        self.platform_label.config(
            text=f"🎮 {self.current_platform.upper()}",
            fg=self.platform_manager.get_platform_color(self.current_platform)
        )
        
        if self.current_platform == 'twitch':
            self.connect_twitch_chat()
        else:
            # Für andere Plattformen: URL anzeigen
            url = self.platform_manager.get_browser_url(self.current_platform, self.channel_name)
            self.display_system_message(f"🔗 Chat öffnen: {url}")
    
    def connect_twitch_chat(self):
        """Twitch Chat Verbindung"""
        def chat_reader():
            try:
                sock = socket.socket()
                sock.connect(('irc.chat.twitch.tv', 6667))
                sock.send("PASS anonymous\r\n".encode('utf-8'))
                sock.send("NICK justinfan12345\r\n".encode('utf-8'))
                sock.send(f"JOIN #{self.channel_name}\r\n".encode('utf-8'))
                
                self.root.after(0, lambda: self.status_label.config(
                    text=f"🟢 {self.lang_manager.get('connected')}", fg='lightgreen'))
                
                while self.running:
                    try:
                        data = sock.recv(2048).decode('utf-8', errors='ignore')
                        
                        if data.startswith('PING'):
                            sock.send("PONG\n".encode('utf-8'))
                            continue
                        
                        if 'PRIVMSG' in data:
                            username = data.split('!')[0][1:]
                            message = data.split('PRIVMSG')[1].split(':', 1)[1].strip()
                            
                            if username and message:
                                self.root.after(0, self.display_message, username, message)
                        
                        time.sleep(0.05)
                        
                    except:
                        time.sleep(1)
                        
            except Exception as e:
                self.root.after(0, lambda: self.status_label.config(
                    text=f"🔴 {self.lang_manager.get('error')}", fg='red'))
        
        thread = threading.Thread(target=chat_reader, daemon=True)
        thread.start()
    
    def display_message(self, username, message):
        """Chat-Nachricht anzeigen"""
        timestamp = datetime.now().strftime("%H:%M")
        
        if len(message) > 150:
            message = message[:147] + "..."
        
        if self.config.get('show_timestamps', True):
            self.chat_display.insert(tk.END, f"[{timestamp}] ", 'time')
        
        self.chat_display.insert(tk.END, f"{username}: ", 'username')
        self.chat_display.insert(tk.END, f"{message}\n")
        
        line_count = int(self.chat_display.index('end-1c').split('.')[0])
        if line_count > self.config.get('max_messages', 100):
            self.chat_display.delete('1.0', '2.0')
        
        self.chat_display.see(tk.END)
    
    def display_system_message(self, message):
        """Systemnachricht"""
        self.chat_display.insert(tk.END, "⚡ ", 'system')
        self.chat_display.insert(tk.END, f"{message}\n", 'system')
        self.chat_display.see(tk.END)
    
    def change_opacity(self, value):
        """Transparenz ändern"""
        self.root.attributes('-alpha', float(value))
        self.config['opacity'] = float(value)
    
    def clear_chat(self):
        """Chat leeren"""
        self.chat_display.delete(1.0, tk.END)
        self.display_system_message(self.lang_manager.get('system_clear'))
    
    def setup_hotkeys(self):
        """Hotkeys"""
        self.root.bind('<F10>', self.toggle_overlay)
        self.root.bind('<F11>', self.quit_overlay)
        self.root.bind('<Escape>', self.toggle_overlay)
    
    def toggle_overlay(self, event=None):
        """Ein-/Ausblenden"""
        if self.visible:
            self.root.withdraw()
            self.hide_btn.config(text=self.lang_manager.get('show'))
            self.visible = False
        else:
            self.root.deiconify()
            self.hide_btn.config(text=self.lang_manager.get('hide'))
            self.visible = True
    
    def quit_overlay(self, event=None):
        """Beenden"""
        self.running = False
        self.root.quit()
    
    def update_ui_language(self):
        """UI Sprache aktualisieren"""
        self.root.title(self.lang_manager.get('window_title'))
        self.hide_btn.config(text=self.lang_manager.get('hide'))
        self.clear_btn.config(text=self.lang_manager.get('clear'))
        self.settings_btn.config(text=self.lang_manager.get('settings'))
        self.move_label.config(text=self.lang_manager.get('move_hint'))
    
    def run(self):
        """Starten"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.quit_overlay()

# ===== START =====
if __name__ == "__main__":
    print("=" * 70)
    print("🎮 UNIVERSAL STREAMING OVERLAY")
    print("=" * 70)
    print("\n💰 SPENDEN (FIX - nicht änderbar):")
    print(f"   PayPal:  {DONATIONS['paypal']['url']}")
    print(f"   Bitcoin: {DONATIONS['bitcoin']['address']}")
    print("\n📌 PLATTFORMEN:")
    print("   • Twitch, YouTube, Kick, TikTok")
    print("\n📌 FEATURES:")
    print("   • Funktioniert mit JEDEM Spiel")
    print("   • Verschiebbar mit Maus")
    print("   • Mehrsprachig (DE/EN)")
    print("   • 2 Spendenoptionen (PayPal + Bitcoin)")
    print("=" * 70)
    
    print("\n🚀 Starte Overlay...")
    print("💡 Einstellungen sind passwortgeschützt!")
    print("   Ziehen zum Verschieben | ⚙️ für Einstellungen\n")
    
    overlay = UniversalOverlay()
    overlay.run()