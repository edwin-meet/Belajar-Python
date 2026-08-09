"""
Langkah 4: Audio — Musik & Sound Effect
=======================================
Topik yang dipelajari:
  - pygame.mixer inisialisasi dan channel management
  - Generate sound effect secara programatik (tanpa file eksternal)
  - Music playback dengan volume control
  - Sound pooling dan efek layering
  - Visualisasi audio (waveform display)

Jalankan script ini untuk melihat demo interaktif.
Tekan ESC atau klik tombol close untuk keluar.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    import pygame
except ImportError:
    print("Pygame tidak terinstall. Jalankan: pip install pygame")
    sys.exit(1)

import math
import random

# ============================================================
# 1. INISIALISASI PYGAME DAN MIXER
# ============================================================
pygame.init()
print("✅ Pygame berhasil diinisialisasi!")

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎮 Langkah 4: Audio System")
clock = pygame.time.Clock()

# Setup mixer (audio engine)
SAMPLE_RATE = 44100
BUFFER_SIZE = 2048
NUM_CHANNELS = 8  # Channel untuk sound effect simultan
MUSIC_CHANNEL = -1  # Channel terpisah untuk musik latar

pygame.mixer.pre_init(SAMPLE_RATE, -16, 2, BUFFER_SIZE)
pygame.mixer.init()

# Setup channel untuk SFX
for i in range(NUM_CHANNELS):
    pygame.mixer.Channel(i)

print(f"   🎵 Mixer: {SAMPLE_RATE}Hz, Stereo, {NUM_CHANNELS} channels")

# ============================================================
# 2. FUNGSI GENERATE SOUND EFFECT (SINUSOIDAL WAVES)
# ============================================================
def generate_tone(freq, duration, sample_rate=SAMPLE_RATE, volume=128):
    """
    Generate sound tone menggunakan gelombang sinus
    
    Args:
        freq: Frekuensi dalam Hz (contoh: 440 = A4 note)
        duration: Durasi dalam detik
        sample_rate: Sample rate (default 44100)
        volume: Amplitudo (0-255, default 128)
    
    Returns:
        pygame.Sound object
    """
    num_samples = int(sample_rate * duration)
    samples = []
    
    for i in range(num_samples):
        # Gelombang sinus: sin(2π * freq * t / sample_rate)
        t = i / sample_rate
        value = math.sin(2 * math.pi * freq * t) * volume
        
        # Envelope (fade in dan fade out untuk menghindari klik)
        if i < sample_rate // 20:  # Fade in 50ms
            envelope = i / (sample_rate // 20)
        elif i > num_samples - sample_rate // 20:  # Fade out 50ms
            envelope = (num_samples - i) / (sample_rate // 20)
        else:
            envelope = 1.0
        
        samples.append(int(value * envelope))
    
    # Konversi ke bytes (16-bit signed little-endian)
    sample_array = pygame.sndarray.make_sound(
        pygame.sndarray.Array3d(samples, (256, 256))
    )
    
    # Fallback: buat Sound langsung dari buffer
    try:
        import array
        arr = array.array('h', samples)
        sound_bytes = arr.tobytes()
        return pygame.sound.Sound(buffer=sound_bytes)
    except Exception:
        # Metode alternatif: create silent then play
        return None

def generate_noise(duration, sample_rate=SAMPLE_RATE):
    """Generate white noise (untuk efek seperti ledakan atau statis)"""
    num_samples = int(sample_rate * duration)
    samples = [random.randint(-32768, 32767) for _ in range(num_samples)]
    
    try:
        import array
        arr = array.array('h', samples)
        return pygame.sound.Sound(buffer=arr.tobytes())
    except Exception:
        return None

def generate_beep(freq1, freq2, duration):
    """Generate beep dengan frekuensi berubah (sweep tone)"""
    num_samples = int(SAMPLE_RATE * duration)
    samples = []
    
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        # Linear interpolation antara freq1 dan freq2
        freq = freq1 + (freq2 - freq1) * (i / num_samples)
        value = math.sin(2 * math.pi * freq * t) * 100
        
        # Envelope
        if i < SAMPLE_RATE // 30:
            envelope = i / (SAMPLE_RATE // 30)
        elif i > num_samples - SAMPLE_RATE // 30:
            envelope = (num_samples - i) / (SAMPLE_RATE // 30)
        else:
            envelope = 1.0
        
        samples.append(int(value * envelope))
    
    try:
        import array
        arr = array.array('h', samples)
        return pygame.sound.Sound(buffer=arr.tobytes())
    except Exception:
        return None

# ============================================================
# 3. SOUND BANK (KOLEKSI SOUND EFFECTS)
# ============================================================
class SoundBank:
    """Manajemen koleksi sound effects"""
    
    def __init__(self):
        self.sounds = {}
        self._load_sounds()
    
    def _load_sounds(self):
        """Load/generate semua sound effects"""
        
        # Note frequencies (musik standar)
        C4 = 261.63
        D4 = 293.66
        E4 = 329.63
        F4 = 349.23
        G4 = 392.00
        A4 = 440.00
        B4 = 493.88
        C5 = 523.25
        
        # Generate sounds (beberapa mungkin gagal jika hardware tidak support)
        try:
            self.sounds['click'] = generate_tone(A4, 0.1, volume=64)
            self.sounds['jump'] = generate_beep(200, 600, 0.2)
            self.sounds['land'] = generate_beep(300, 150, 0.15)
            self.sounds['coin'] = generate_tone(E4, 0.15, volume=80)
            self.sounds['powerup'] = generate_beep(400, 800, 0.3)
            self.sounds['hurt'] = generate_beep(400, 200, 0.25)
            self.sounds['explosion'] = generate_noise(0.4)
            self.sounds['melody_c'] = generate_tone(C4, 0.3, volume=60)
            self.sounds['melody_e'] = generate_tone(E4, 0.3, volume=60)
            self.sounds['melody_g'] = generate_tone(G4, 0.3, volume=60)
        except Exception as e:
            print(f"   ⚠️  Beberapa sound gagal dibuat: {e}")
        
        loaded = len(self.sounds)
        print(f"   🔊 Sound bank: {loaded} sounds loaded")
    
    def play(self, name, volume=1.0):
        """Play sound effect dengan volume control"""
        if name in self.sounds and self.sounds[name]:
            self.sounds[name].set_volume(volume)
            self.sounds[name].play()

# ============================================================
# 4. KELAS AUDIO VISUALIZER
# ============================================================
class AudioVisualizer:
    """Visualisasi audio waveform di layar"""
    
    def __init__(self, x, y, width=300, height=100):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.bars = [0] * 20  # 20 bars untuk visualizer
        self.active = False
    
    def pulse(self):
        """Aktifkan visualizer saat ada audio yang diputar"""
        self.active = True
        for i in range(len(self.bars)):
            self.bars[i] = random.randint(10, 80)
    
    def decay(self):
        """Kurangi nilai bars secara bertahap (fade out effect)"""
        if not self.active:
            for i in range(len(self.bars)):
                self.bars[i] = max(2, self.bars[i] - random.randint(1, 5))
    
    def draw(self, surface):
        """Render audio visualizer"""
        bar_width = self.width // len(self.bars)
        
        for i, bar_height in enumerate(self.bars):
            # Warna berdasarkan tinggi bar (gradient hijau → kuning → merah)
            ratio = bar_height / 80
            if ratio < 0.5:
                color = (0, int(255 * (1 - ratio * 2)), 100)
            elif ratio < 0.75:
                color = (int(255 * ((ratio - 0.5) * 4)), 
                        int(255 * (1 - (ratio - 0.5) * 2)), 0)
            else:
                color = (255, int(255 * (1 - (ratio - 0.75) * 4)), 0)
            
            # Gambar bar
            rect_height = max(2, int(bar_height / 80 * self.height))
            pygame.draw.rect(surface, color, 
                           (self.x + i * bar_width, 
                            self.y + self.height - rect_height,
                            bar_width - 2, rect_height))

# ============================================================
# 5. KELAS PLAYER DENGAN AUDIO FEEDBACK
# ============================================================
class AudioPlayer:
    """Player yang menghasilkan audio feedback saat berinteraksi"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 30
        self.speed = 5
        self.color = (0, 255, 255)
        self.last_sound_time = 0
        self.sound_cooldown = 200  # ms antara setiap sound
    
    def update(self, keys, current_time):
        """Update posisi dan trigger sounds"""
        moved = False
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
            moved = True
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
            moved = True
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
            moved = True
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
            moved = True
        
        # Batasi di dalam area game
        self.x = max(50, min(WIDTH - 250, self.x))
        self.y = max(70, min(HEIGHT - 100, self.y))
        
        return moved
    
    def draw(self, surface):
        """Render player"""
        rect = pygame.Rect(
            self.x - self.size // 2,
            self.y - self.size // 2,
            self.size, self.size
        )
        pygame.draw.rect(surface, self.color, rect, border_radius=5)
        pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=5)

# ============================================================
# 6. KELAS TOMBOL INTERAKTIF (BUTTON DENGAN AUDIO FEEDBACK)
# ============================================================
class AudioButton:
    """Tombol yang bisa diklik dengan audio feedback"""
    
    def __init__(self, x, y, width, height, text, sound_name, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.sound_name = sound_name
        self.color = color
        self.hover_color = tuple(min(255, c + 40) for c in color)
        self.is_hovered = False
        self.click_anim = 0
    
    def update(self, mouse_pos):
        """Cek apakah mouse hover di atas tombol"""
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        if self.click_anim > 0:
            self.click_anim -= 1
    
    def handle_click(self, sound_bank):
        """Handle klik pada tombol"""
        if self.sound_name:
            sound_bank.play(self.sound_name)
        self.click_anim = 10
        return True
    
    def draw(self, surface):
        """Render tombol"""
        # Background
        color = self.hover_color if self.is_hovered else self.color
        
        # Animasi klik (flash putih)
        if self.click_anim > 0:
            flash_intensity = self.click_anim / 10
            color = tuple(int(c + (255 - c) * flash_intensity) for c in color)
        
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, WHITE, self.rect, width=2, border_radius=8)
        
        # Text
        text_surf = font_small.render(self.text, True, BLACK)
        surface.blit(text_surf, 
                    (self.rect.centerx - text_surf.get_width() // 2,
                     self.rect.centery - text_surf.get_height() // 2))

# ============================================================
# 7. WARNA DAN FONT
# ============================================================
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
DARK_BG = (25, 25, 40)
PANEL_BG = (35, 35, 55)
GRAY = (128, 128, 128)

font_large = pygame.font.Font(None, 48)
font_medium = pygame.font.Font(None, 32)
font_small = pygame.font.Font(None, 24)
font_tiny = pygame.font.Font(None, 18)

# ============================================================
# 8. INISIALISASI OBJEK GAME
# ============================================================
sound_bank = SoundBank()
player = AudioPlayer(200, HEIGHT // 2)
visualizer = AudioVisualizer(WIDTH - 320, HEIGHT // 2 - 150, 280, 120)

# Buat tombol-tombol interaktif
buttons = [
    AudioButton(600, 100, 140, 40, "🔊 Click", 'click', (100, 150, 200)),
    AudioButton(600, 155, 140, 40, "⬆️ Jump", 'jump', (80, 180, 120)),
    AudioButton(600, 210, 140, 40, "🪙 Coin", 'coin', (200, 180, 50)),
    AudioButton(600, 265, 140, 40, "⚡ Powerup", 'powerup', (150, 100, 200)),
    AudioButton(600, 320, 140, 40, "💥 Boom!", 'explosion', (200, 80, 50)),
    AudioButton(600, 375, 140, 40, "🎵 Melody", 'melody_c', (100, 100, 180)),
]

# Volume control
master_volume = 1.0
music_volume = 0.7

print(f"\n🎮 Demo Audio System dimulai!")
print("   WASD / Arrow Keys → Gerakkan player")
print("   Klik tombol       → Putar sound effect")
print("   M                 → Toggle musik latar")
print("   +/-               → Volume up/down")
print("   ESC               → Keluar\n")

# ============================================================
# 9. GAME LOOP UTAMA
# ============================================================
running = True
music_playing = False
note_index = 0
notes = ['melody_c', 'melody_e', 'melody_g']

while running:
    current_time = pygame.time.get_ticks()
    
    # --- A. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            
            elif event.key == pygame.K_m:
                # Toggle musik (loop melody sederhana)
                music_playing = not music_playing
                status = "ON" if music_playing else "OFF"
                print(f"   🎵 Musik latar: {status}")
            
            elif event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                master_volume = min(1.0, master_volume + 0.1)
                print(f"   🔊 Volume: {master_volume:.1f}")
            
            elif event.key == pygame.K_MINUS:
                master_volume = max(0.0, master_volume - 0.1)
                print(f"   🔉 Volume: {master_volume:.1f}")
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Klik kiri
                mx, my = pygame.mouse.get_pos()
                
                # Cek apakah klik pada tombol
                for btn in buttons:
                    if btn.rect.collidepoint(mx, my):
                        btn.handle_click(sound_bank)
                        visualizer.pulse()
    
    # --- B. UPDATE LOGIC ---
    keys = pygame.key.get_pressed()
    player.update(keys, current_time)
    
    # Update tombol (hover detection)
    mouse_pos = pygame.mouse.get_pos()
    for btn in buttons:
        btn.update(mouse_pos)
    
    # Update visualizer
    visualizer.decay()
    
    # Auto-play melody jika musik aktif
    if music_playing and current_time % 500 < 20:
        sound = notes[note_index % len(notes)]
        sound_bank.play(sound, volume=music_volume)
        note_index += 1
        visualizer.pulse()
    
    # --- C. RENDER ---
    screen.fill(DARK_BG)
    
    # Panel atas (HUD)
    hud_height = 55
    pygame.draw.rect(screen, PANEL_BG, (0, 0, WIDTH, hud_height))
    pygame.draw.line(screen, (60, 60, 80), (0, hud_height), (WIDTH, hud_height))
    
    # Judul di HUD
    title = font_medium.render("🎮 Audio System Demo", True, WHITE)
    screen.blit(title, (15, 12))
    
    # Status audio di HUD
    music_status = "🎵 Musik: ON" if music_playing else "🔇 Musik: OFF"
    vol_text = font_small.render(
        f"{music_status} | Volume: {master_volume:.0%}", 
        True, GREEN if music_playing else GRAY
    )
    screen.blit(vol_text, (15, 35))
    
    # --- D. AREA GAME UTAMA ---
    # Label area
    area_label = font_tiny.render("GAME AREA", True, (50, 50, 70))
    screen.blit(area_label, (10, hud_height + 5))
    
    # Grid background
    for x in range(hud_height + 20, WIDTH - 300, 40):
        pygame.draw.line(screen, (35, 35, 50), 
                        (x, hud_height + 20), (x, HEIGHT - 60))
    for y in range(hud_height + 20, HEIGHT - 60, 40):
        pygame.draw.line(screen, (35, 35, 50), 
                        (hud_height + 20, y), (WIDTH - 300, y))
    
    # Render player dan visualizer
    player.draw(screen)
    visualizer.draw(screen)
    
    # Label visualizer
    viz_label = font_tiny.render("AUDIO VISUALIZER", True, GRAY)
    screen.blit(viz_label, (WIDTH - 320, HEIGHT // 2 - 170))
    
    # --- E. PANEL TOMBOL (KANAN) ---
    btn_panel_x = WIDTH - 280
    pygame.draw.rect(screen, PANEL_BG, 
                    (btn_panel_x - 10, hud_height + 5, 270, HEIGHT - hud_height - 65))
    
    panel_title = font_small.render("🔊 Sound Buttons", True, WHITE)
    screen.blit(panel_title, (btn_panel_x, hud_height + 15))
    
    for btn in buttons:
        # Update posisi tombol ke panel kanan
        btn.rect.x = btn_panel_x + 10
        btn.draw(screen)
    
    # --- F. PANEL BAWAH (INFO BAR) ---
    info_bar_y = HEIGHT - 45
    pygame.draw.rect(screen, PANEL_BG, 
                    (0, info_bar_y, WIDTH, 45))
    
    info_text1 = font_tiny.render(
        "WASD/Arrows: Move | Click Buttons: Play Sound | M: Toggle Music",
        True, GRAY
    )
    screen.blit(info_text1, (WIDTH // 2 - info_text1.get_width() // 2, 
                           info_bar_y + 8))
    
    info_text2 = font_tiny.render(
        "+/- : Volume Up/Down | ESC: Quit",
        True, GRAY
    )
    screen.blit(info_text2, (WIDTH // 2 - info_text2.get_width() // 2, 
                           info_bar_y + 28))
    
    # FPS counter
    fps = clock.get_fps()
    fps_text = font_small.render(f"FPS: {fps:.1f}", True, GREEN)
    screen.blit(fps_text, (WIDTH - 100, info_bar_y + 12))
    
    # Update display dan kontrol FPS
    pygame.display.flip()
    clock.tick(60)

# ============================================================
# 10. CLEANUP
# ============================================================
pygame.mixer.quit()
pygame.quit()
print("\n✅ Demo Audio System ditutup.")
