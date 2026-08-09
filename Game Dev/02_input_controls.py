"""
Langkah 2: Input & Controls — Keyboard, Mouse, Joystick
======================================================
Topik yang dipelajari:
  - Keyboard polling (pygame.key.get_pressed)
  - Event-based keyboard input (KEYDOWN/KEYUP)
  - Mouse tracking (posisi, klik, scroll)
  - Joystick/Gamepad detection dan input
  - Analog stick deadzone handling

Jalankan script ini untuk menguji semua jenis input.
Tekan ESC atau klik tombol close untuk keluar.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    import pygame
except ImportError:
    print("Pygame tidak terinstall. Jalankan: pip install pygame")
    sys.exit(1)

# ============================================================
# 1. INISIALISASI
# ============================================================
pygame.init()
print("✅ Pygame diinisialisasi!")

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎮 Langkah 2: Input & Controls")
clock = pygame.time.Clock()

# Inisialisasi joystick/gamepad
num_joysticks = pygame.joystick.get_count()
joysticks = []
if num_joysticks > 0:
    for i in range(num_joysticks):
        js = pygame.joystick.Joystick(i)
        js.init()
        joysticks.append(js)
        print(f"   🎮 Joystick {i}: {js.get_name()}")
else:
    print("   ℹ️  Tidak ada joystick/gamepad terdeteksi (tidak masalah)")

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
MAGENTA = (255, 0, 255)
ORANGE = (255, 165, 0)
DARK_BG = (25, 25, 40)
PANEL_BG = (35, 35, 55)

# Font
font_large = pygame.font.Font(None, 48)
font_medium = pygame.font.Font(None, 32)
font_small = pygame.font.Font(None, 24)
font_tiny = pygame.font.Font(None, 18)

# ============================================================
# 2. KELAS PLAYER DENGAN INPUT HANDLING LENGKAP
# ============================================================
class Player:
    """Player yang merespons semua jenis input"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 40
        self.speed = 6
        self.boost_speed = 12
        self.color = CYAN
        
        # State untuk animasi
        self.facing_right = True
        self.is_jumping = False
        self.jump_height = 0
        self.rotation = 0
    
    def handle_keyboard(self, keys):
        """Handle keyboard input (polling)"""
        moved = False
        
        # Gerakan dasar WASD / Arrow Keys
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
            self.facing_right = False
            moved = True
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
            self.facing_right = True
            moved = True
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
            moved = True
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
            moved = True
        
        # Boost (tahan SHIFT untuk lari cepat)
        if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
            speed_mult = 2
        else:
            speed_mult = 1
        
        # Batasi di dalam layar
        margin_top = 60
        self.x = max(self.size // 2, min(WIDTH - self.size // 2, self.x))
        self.y = max(self.size // 2 + margin_top, min(HEIGHT - self.size // 2, self.y))
        
        return moved
    
    def handle_joystick(self, joysticks):
        """Handle input dari joystick/gamepad"""
        if not joysticks:
            return False
        
        moved = False
        js = joysticks[0]  # Gunakan joystick pertama
        
        # Analog stick kiri (axis 0 = horizontal, axis 1 = vertical)
        left_stick_x = js.get_axis(0)
        left_stick_y = js.get_axis(1)
        
        # Deadzone — abaikan nilai kecil untuk menghindari drift
        deadzone = 0.2
        if abs(left_stick_x) > deadzone:
            self.x += int(left_stick_x * self.speed * 3)
            moved = True
        if abs(left_stick_y) > deadzone:
            self.y += int(left_stick_y * self.speed * 3)
            moved = True
        
        # Batasi di dalam layar
        margin_top = 60
        self.x = max(self.size // 2, min(WIDTH - self.size // 2, self.x))
        self.y = max(self.size // 2 + margin_top, min(HEIGHT - self.size // 2, self.y))
        
        return moved
    
    def draw(self, surface):
        """Render player"""
        # Body (persegi dengan rounded corners)
        rect = pygame.Rect(
            self.x - self.size // 2,
            self.y - self.size // 2,
            self.size, self.size
        )
        pygame.draw.rect(surface, self.color, rect, border_radius=8)
        pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=8)
        
        # Mata (menunjukkan arah facing)
        eye_offset = 6 if self.facing_right else -6
        pygame.draw.circle(surface, BLACK, 
                          (self.x + eye_offset - 4, self.y - 5), 4)
        pygame.draw.circle(surface, BLACK, 
                          (self.x + eye_offset + 4, self.y - 5), 4)

# ============================================================
# 3. MOUSE TRACKER (VISUALISASI INPUT MOUSE)
# ============================================================
class MouseTracker:
    """Visualisasi posisi dan klik mouse"""
    
    def __init__(self):
        self.x = 0
        self.y = 0
        self.left_click = False
        self.right_click = False
        self.scroll_value = 0
        self.click_history = []  # Riwayat klik (untuk visualisasi)
        self.max_history = 30
    
    def update(self, event):
        """Update state dari event"""
        if event.type == pygame.MOUSEMOTION:
            self.x, self.y = event.pos
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Klik kiri
                self.left_click = True
                self.click_history.append((self.x, self.y, 'L'))
            elif event.button == 3:  # Klik kanan
                self.right_click = True
                self.click_history.append((self.x, self.y, 'R'))
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                self.left_click = False
            elif event.button == 3:
                self.right_click = False
        
        elif event.type == pygame.MOUSEWHEEL:
            self.scroll_value += event.y
        
        # Batasi history
        if len(self.click_history) > self.max_history:
            self.click_history.pop(0)
    
    def draw(self, surface):
        """Render visualisasi mouse"""
        # Cursor crosshair
        pygame.draw.line(surface, RED, 
                        (self.x - 15, self.y), (self.x + 15, self.y), width=2)
        pygame.draw.line(surface, RED, 
                        (self.x, self.y - 15), (self.x, self.y + 15), width=2)
        
        # Riwayat klik
        for i, (cx, cy, btn) in enumerate(self.click_history):
            alpha = i / len(self.click_history)
            color = GREEN if btn == 'L' else MAGENTA
            size = int(8 * alpha)
            pygame.draw.circle(surface, color, (cx, cy), max(1, size))

# ============================================================
# 4. KEYBOARD STATE VISUALIZER
# ============================================================
class KeyVisualizer:
    """Tampilkan status tombol keyboard secara visual"""
    
    # Mapping tombol penting untuk ditampilkan
    IMPORTANT_KEYS = {
        pygame.K_w: 'W', pygame.K_a: 'A', 
        pygame.K_s: 'S', pygame.K_d: 'D',
        pygame.K_LEFT: '←', pygame.K_RIGHT: '→',
        pygame.K_UP: '↑', pygame.K_DOWN: '↓',
        pygame.K_LSHIFT: 'Shift', pygame.K_SPACE: 'Space',
    }
    
    def __init__(self):
        self.pressed_keys = set()  # Semua tombol yang sedang ditekan
    
    def update(self, event):
        """Track key events"""
        if event.type == pygame.KEYDOWN:
            self.pressed_keys.add(event.key)
        elif event.type == pygame.KEYUP:
            self.pressed_keys.discard(event.key)
    
    def draw(self, surface, x_start, y_start):
        """Render status tombol-tombol penting"""
        keys = list(self.__class__.IMPORTANT_KEYS.items())
        
        for i, (key_code, label) in enumerate(keys):
            col = i % 4
            row = i // 4
            
            bx = x_start + col * 70
            by = y_start + row * 50
            
            # Warna tombol: hijau jika ditekan, abu-abu jika tidak
            if key_code in self.pressed_keys:
                color = GREEN
                text_color = BLACK
            else:
                color = (60, 60, 80)
                text_color = GRAY
            
            # Gambar tombol
            pygame.draw.rect(surface, color, 
                           (bx, by, 60, 40), border_radius=5)
            
            # Label tombol
            label_surf = font_small.render(label, True, text_color)
            surface.blit(label_surf, 
                        (bx + 30 - label_surf.get_width() // 2,
                         by + 20 - label_surf.get_height() // 2))

# ============================================================
# 5. INISIALISASI OBJEK GAME
# ============================================================
GRAY = (128, 128, 128)
player = Player(WIDTH // 2, HEIGHT // 2)
mouse_tracker = MouseTracker()
key_visualizer = KeyVisualizer()

# Log untuk menampilkan event keyboard (teks)
event_log = []
MAX_LOG = 8

def add_log(msg):
    """Tambah pesan ke log"""
    event_log.append(msg)
    if len(event_log) > MAX_LOG:
        event_log.pop(0)

print("\n🎮 Demo Input & Controls dimulai!")
print("   WASD / Arrow Keys → Gerakkan player")
print("   SHIFT             → Boost (lari cepat)")
print("   Mouse Click       → Tandai posisi")
print("   Mouse Scroll      → Lihat scroll value")
print("   ESC               → Keluar\n")

# ============================================================
# 6. GAME LOOP UTAMA
# ============================================================
running = True
while running:
    # --- A. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            
            # Log key events (untuk debugging)
            key_name = pygame.key.name(event.key)
            add_log(f"Key DOWN: {key_name}")
        
        elif event.type == pygame.KEYUP:
            key_name = pygame.key.name(event.key)
            add_log(f"Key UP:   {key_name}")
        
        # Update mouse tracker dari event
        mouse_tracker.update(event)
        key_visualizer.update(event)
    
    # --- B. UPDATE LOGIC ---
    keys = pygame.key.get_pressed()
    kb_moved = player.handle_keyboard(keys)
    js_moved = player.handle_joystick(joysticks)
    
    # --- C. RENDER ---
    screen.fill(DARK_BG)
    
    # Panel atas (HUD)
    hud_height = 55
    pygame.draw.rect(screen, PANEL_BG, (0, 0, WIDTH, hud_height))
    pygame.draw.line(screen, (60, 60, 80), (0, hud_height), (WIDTH, hud_height))
    
    # Judul di HUD
    title = font_medium.render("🎮 Input & Controls Demo", True, WHITE)
    screen.blit(title, (15, 12))
    
    # Status input di HUD
    status_parts = []
    if kb_moved:
        status_parts.append("⌨️ Keyboard")
    if js_moved:
        status_parts.append("🎮 Joystick")
    if mouse_tracker.left_click:
        status_parts.append("🖱️ L-Click")
    if mouse_tracker.right_click:
        status_parts.append("🖱️ R-Click")
    
    if status_parts:
        status_text = font_small.render(
            "Active: " + " | ".join(status_parts), 
            True, GREEN
        )
    else:
        status_text = font_small.render("Tidak ada input aktif", True, GRAY)
    screen.blit(status_text, (15, 35))
    
    # Scroll value di HUD (kanan)
    scroll_text = font_small.render(
        f"Scroll: {mouse_tracker.scroll_value}", True, YELLOW
    )
    screen.blit(scroll_text, (WIDTH - 200, 15))
    
    mouse_pos_text = font_small.render(
        f"Mouse: ({mouse_tracker.x}, {mouse_tracker.y})", True, GRAY
    )
    screen.blit(mouse_pos_text, (WIDTH - 200, 35))
    
    # --- D. AREA GAME UTAMA ---
    # Label area
    area_label = font_tiny.render("GAME AREA", True, (50, 50, 70))
    screen.blit(area_label, (10, hud_height + 5))
    
    # Grid background di area game
    grid_start = hud_height + 20
    for x in range(grid_start, WIDTH, 40):
        pygame.draw.line(screen, (35, 35, 50), 
                        (x, grid_start), (x, HEIGHT - 160))
    for y in range(grid_start, HEIGHT - 160, 40):
        pygame.draw.line(screen, (35, 35, 50), 
                        (grid_start, y), (WIDTH, y))
    
    # Render objek game
    player.draw(screen)
    mouse_tracker.draw(screen)
    
    # --- E. PANEL BAWAH (KEYBOARD VISUALIZER & EVENT LOG) ---
    panel_y = HEIGHT - 150
    
    # Separator
    pygame.draw.line(screen, (60, 60, 80), 
                    (0, panel_y - 10), (WIDTH, panel_y - 10))
    
    # Keyboard visualizer (kiri bawah)
    kb_label = font_tiny.render("KEYBOARD STATE:", True, GRAY)
    screen.blit(kb_label, (15, panel_y))
    key_visualizer.draw(screen, 15, panel_y + 20)
    
    # Event log (kanan bawah)
    log_x = WIDTH // 2 + 40
    log_label = font_tiny.render("EVENT LOG:", True, GRAY)
    screen.blit(log_label, (log_x, panel_y))
    
    for i, msg in enumerate(event_log):
        log_text = font_tiny.render(msg, True, CYAN)
        screen.blit(log_text, (log_x, panel_y + 20 + i * 18))
    
    # FPS counter
    fps = clock.get_fps()
    fps_text = font_small.render(f"FPS: {fps:.1f}", True, GREEN)
    screen.blit(fps_text, (WIDTH - 100, HEIGHT - 35))
    
    # Info bar di paling bawah
    info_bar_y = HEIGHT - 20
    pygame.draw.rect(screen, PANEL_BG, 
                    (0, info_bar_y, WIDTH, 20))
    info_text = font_tiny.render(
        "WASD/Arrows: Move | Shift: Boost | Mouse: Click & Scroll | ESC: Quit",
        True, GRAY
    )
    screen.blit(info_text, (WIDTH // 2 - info_text.get_width() // 2, 
                           info_bar_y + 3))
    
    # Update display dan kontrol FPS
    pygame.display.flip()
    clock.tick(60)

# ============================================================
# 7. CLEANUP
# ============================================================
pygame.quit()
print("\n✅ Demo Input & Controls ditutup.")
