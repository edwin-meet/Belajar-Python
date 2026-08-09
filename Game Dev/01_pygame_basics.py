"""
Langkah 1: Pygame Basics — Window, Sprite, Event Loop
=====================================================
Topik yang dipelajari:
  - Inisialisasi Pygame dan setup window
  - Game loop utama (update → render → event handling)
  - Rendering dasar (warna, bentuk, teks)
  - Sprite movement dengan keyboard
  - FPS counter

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

# ============================================================
# 1. INISIALISASI PYGAME
# ============================================================
pygame.init()
print("✅ Pygame berhasil diinisialisasi!")
print(f"   Versi Pygame: {pygame.version.ver}")

# Setup display (window game)
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎮 Langkah 1: Pygame Basics")

# Clock untuk kontrol FPS
clock = pygame.time.Clock()
TARGET_FPS = 60

# ============================================================
# 2. WARNA DAN KONSTANTA
# ============================================================
# Warna dalam format RGB (Red, Green, Blue), nilai 0-255
WHITE    = (255, 255, 255)
BLACK    = (0, 0, 0)
RED      = (255, 0, 0)
GREEN    = (0, 255, 0)
BLUE     = (0, 0, 255)
YELLOW   = (255, 255, 0)
CYAN     = (0, 255, 255)
MAGENTA  = (255, 0, 255)
ORANGE   = (255, 165, 0)
GRAY     = (128, 128, 128)
DARK_BG  = (30, 30, 50)

# ============================================================
# 3. FONT SETUP
# ============================================================
try:
    font_large = pygame.font.Font(None, 48)
    font_medium = pygame.font.Font(None, 32)
    font_small = pygame.font.Font(None, 24)
except Exception:
    # Fallback ke default font
    font_large = pygame.font.SysFont("arial", 48)
    font_medium = pygame.font.SysFont("arial", 32)
    font_small = pygame.font.SysFont("arial", 24)

# ============================================================
# 4. KELAS PLAYER (SPRITE SEDERHANA)
# ============================================================
class Player:
    """Sprite player yang bisa digerakkan dengan keyboard"""
    
    def __init__(self, x, y, size=30):
        self.x = x
        self.y = y
        self.size = size
        self.speed = 5
        self.color = CYAN
        self.trail = []  # Jejak pergerakan (efek visual)
        self.max_trail = 20
    
    def update(self, keys):
        """Update posisi berdasarkan input keyboard"""
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
        
        # Batasi agar tidak keluar layar (boundary clamping)
        self.x = max(self.size // 2, min(WIDTH - self.size // 2, self.x))
        self.y = max(self.size // 2 + 50, min(HEIGHT - self.size // 2, self.y))
        
        # Simpan posisi ke trail (efek visual)
        self.trail.append((self.x, self.y))
        if len(self.trail) > self.max_trail:
            self.trail.pop(0)
    
    def draw(self, surface):
        """Render sprite dan trail-nya"""
        # Gambar trail (jejak transparan)
        for i, (tx, ty) in enumerate(self.trail):
            alpha = i / len(self.trail)  # Fade out effect
            size = int(self.size * alpha * 0.5)
            if size > 0:
                pygame.draw.circle(surface, 
                                   (int(0 * alpha), int(255 * alpha), int(255 * alpha)),
                                   (tx, ty), size // 2)
        
        # Gambar player utama (persegi dengan border)
        rect = pygame.Rect(
            self.x - self.size // 2,
            self.y - self.size // 2,
            self.size, self.size
        )
        pygame.draw.rect(surface, self.color, rect, border_radius=5)
        pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=5)
        
        # Gambar "mata" (dekorasi lucu)
        eye_size = 4
        pygame.draw.circle(surface, BLACK, 
                          (self.x - 6, self.y - 4), eye_size)
        pygame.draw.circle(surface, BLACK, 
                          (self.x + 6, self.y - 4), eye_size)

# ============================================================
# 5. KELAS BULLET/PROJECTILE
# ============================================================
class Bullet:
    """Peluru yang ditembakkan dengan klik mouse"""
    
    def __init__(self, x, y, target_x, target_y):
        self.x = x
        self.y = y
        self.speed = 8
        
        # Hitung arah menuju target (normalisasi vektor)
        dx = target_x - x
        dy = target_y - y
        dist = max(1, (dx**2 + dy**2)**0.5)
        self.vx = (dx / dist) * self.speed
        self.vy = (dy / dist) * self.speed
        self.alive = True
    
    def update(self):
        """Update posisi dan cek apakah sudah keluar layar"""
        self.x += self.vx
        self.y += self.vy
        
        # Hapus jika keluar layar
        if self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT:
            self.alive = False
    
    def draw(self, surface):
        """Render peluru"""
        pygame.draw.circle(surface, YELLOW, (int(self.x), int(self.y)), 6)
        pygame.draw.circle(surface, WHITE, (int(self.x), int(self.y)), 3)

# ============================================================
# 6. KELAS TARGET (OBJEK YANG DAPAT DI TEMBAK)
# ============================================================
import random

class Target:
    """Target yang muncul secara acak dan bisa dihancurkan"""
    
    def __init__(self):
        self.x = random.randint(50, WIDTH - 50)
        self.y = random.randint(70, HEIGHT - 50)
        self.radius = random.randint(15, 30)
        self.color = random.choice([RED, GREEN, ORANGE, MAGENTA])
        self.alive = True
        self.pulse = 0
    
    def update(self):
        """Animasi pulse (denyut)"""
        self.pulse += 0.1
    
    def draw(self, surface):
        """Render target dengan efek pulse"""
        import math
        r = self.radius + int(3 * math.sin(self.pulse))
        pygame.draw.circle(surface, self.color, (self.x, self.y), r)
        pygame.draw.circle(surface, WHITE, (self.x, self.y), r, width=2)

# ============================================================
# 7. INISIALISASI OBJEK GAME
# ============================================================
player = Player(WIDTH // 2, HEIGHT // 2)
bullets = []
targets = [Target() for _ in range(5)]
score = 0
spawn_timer = 0

print("\n🎮 Game dimulai!")
print("   WASD / Arrow Keys → Gerakkan player")
print("   Mouse Click       → Tembak peluru")
print("   ESC               → Keluar\n")

# ============================================================
# 8. GAME LOOP UTAMA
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
            
            # Spasi untuk spawn target baru
            if event.key == pygame.K_SPACE and len(targets) < 15:
                targets.append(Target())
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Klik kiri
                mx, my = pygame.mouse.get_pos()
                bullets.append(Bullet(player.x, player.y, mx, my))
    
    # --- B. UPDATE LOGIC ---
    keys = pygame.key.get_pressed()
    player.update(keys)
    
    # Update semua peluru
    for bullet in bullets[:]:
        bullet.update()
        if not bullet.alive:
            bullets.remove(bullet)
    
    # Update semua target dan cek collision dengan peluru
    for target in targets[:]:
        target.update()
        
        # Cek apakah peluru mengenai target (circle-circle collision)
        for bullet in bullets[:]:
            dx = bullet.x - target.x
            dy = bullet.y - target.y
            dist = (dx**2 + dy**2)**0.5
            
            if dist < target.radius + 6:  # radius target + radius peluru
                target.alive = False
                bullet.alive = False
                score += 10
    
    # Hapus objek yang sudah tidak aktif
    targets = [t for t in targets if t.alive]
    
    # Spawn target baru secara berkala
    spawn_timer += 1
    if spawn_timer > 120 and len(targets) < 10:  # Setiap ~2 detik
        targets.append(Target())
        spawn_timer = 0
    
    # --- C. RENDER (GAMBAR KE LAYAR) ---
    screen.fill(DARK_BG)  # Background gelap
    
    # Gambar grid di background (efek visual)
    for x in range(0, WIDTH, 40):
        pygame.draw.line(screen, (40, 40, 60), (x, 50), (x, HEIGHT))
    for y in range(0, HEIGHT, 40):
        pygame.draw.line(screen, (40, 40, 60), (0, y), (WIDTH, y))
    
    # Gambar semua objek game
    player.draw(screen)
    for bullet in bullets:
        bullet.draw(screen)
    for target in targets:
        target.draw(screen)
    
    # --- D. UI / HUD (HEADS-UP DISPLAY) ---
    # Score text
    score_text = font_medium.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 5))
    
    # FPS counter
    fps = clock.get_fps()
    fps_text = font_small.render(f"FPS: {fps:.1f}", True, GREEN)
    screen.blit(fps_text, (WIDTH - 120, 5))
    
    # Info text di bawah HUD bar
    info_y = HEIGHT - 30
    info_text = font_small.render(
        "WASD/Arrows: Move | Click: Shoot | Space: Spawn Target | ESC: Quit",
        True, GRAY
    )
    screen.blit(info_text, (10, info_y))
    
    # Jumlah target dan peluru aktif
    count_text = font_small.render(
        f"Targets: {len(targets)} | Bullets: {len(bullets)}",
        True, GRAY
    )
    screen.blit(count_text, (WIDTH // 2 - count_text.get_width() // 2, info_y))
    
    # HUD bar separator
    pygame.draw.line(screen, (60, 60, 80), (0, 45), (WIDTH, 45))
    pygame.draw.line(screen, (60, 60, 80), (0, HEIGHT - 40), (WIDTH, HEIGHT - 40))
    
    # Update display dan kontrol FPS
    pygame.display.flip()
    clock.tick(TARGET_FPS)

# ============================================================
# 9. CLEANUP
# ============================================================
print(f"\n🏁 Game berakhir! Score akhir: {score}")
pygame.quit()
print("✅ Pygame ditutup dengan baik.")
