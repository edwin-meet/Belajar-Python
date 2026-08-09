"""
Langkah 3: Collision & Physics — Deteksi Tabrakan, Gravitasi Sederhana
=====================================================================
Topik yang dipelajari:
  - AABB collision (Axis-Aligned Bounding Box)
  - Circle-circle collision detection
  - Gravitasi dan simulasi fisika sederhana
  - Pymunk physics engine integration
  - Rigid body dynamics (benda kaku)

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

try:
    import pymunk
except ImportError:
    print("Pymunk tidak terinstall. Jalankan: pip install pymunk")
    sys.exit(1)

import math
import random

# ============================================================
# 1. INISIALISASI PYGAME DAN PYMUNK
# ============================================================
pygame.init()
print("✅ Pygame dan Pymunk berhasil diinisialisasi!")

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎮 Langkah 3: Collision & Physics")
clock = pygame.time.Clock()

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
# 2. SETUP PYMUNK PHYSICS SPACE
# ============================================================
space = pymunk.Space()

# Gravitasi (arah ke bawah)
GRAVITY_X = 0
GRAVITY_Y = 980  # Pixel per detik kuadrat
space.gravity = GRAVITY_X, GRAVITY_Y

print(f"   Gravitasi: ({GRAVITY_X}, {GRAVITY_Y}) px/s²")

# ============================================================
# 3. FUNGSI HELPER — COLLISION DETECTION MANUAL (tanpa Pymunk)
# ============================================================
def check_aabb_collision(rect1, rect2):
    """
    AABB Collision Detection (Axis-Aligned Bounding Box)
    
    Dua rectangle bertabrakan jika sisi-sisinya saling overlap.
    Ini adalah metode collision detection paling sederhana dan cepat.
    
    Args:
        rect1: pygame.Rect pertama
        rect2: pygame.Rect kedua
    
    Returns:
        bool: True jika terjadi tabrakan
    """
    return rect1.colliderect(rect2)

def check_circle_collision(x1, y1, r1, x2, y2, r2):
    """
    Circle-Circle Collision Detection
    
    Dua lingkaran bertabrakan jika jarak pusatnya kurang dari 
    jumlah radius keduanya.
    
    Args:
        x1, y1, r1: Pusat dan radius lingkaran 1
        x2, y2, r2: Pusat dan radius lingkaran 2
    
    Returns:
        bool: True jika terjadi tabrakan
    """
    dx = x2 - x1
    dy = y2 - y1
    distance = math.sqrt(dx * dx + dy * dy)
    return distance < (r1 + r2)

def check_point_in_rect(px, py, rect):
    """Cek apakah titik berada di dalam rectangle"""
    return rect.collidepoint(px, py)

# ============================================================
# 4. KELAS BOLA (PHYSICS OBJECT — LINGKARAN)
# ============================================================
class PhysicsBall:
    """Bola yang mengikuti hukum fisika Pymunk"""
    
    def __init__(self, x, y, radius=20):
        self.radius = radius
        
        # Massa dan moment of inertia
        mass = 1.0
        moment = pymunk.moment_for_circle(mass, 0, radius, (0, 0))
        
        # Buat rigid body
        self.body = pymunk.Body(mass, moment)
        self.body.position = x, y
        
        # Kecepatan awal acak
        self.body.velocity = random.uniform(-200, 200), random.uniform(-300, -100)
        
        # Buat shape (lingkaran)
        self.shape = pymunk.Circle(self.body, radius)
        self.shape.friction = 0.5       # Gesekan
        self.shape.restitution = 0.7    # Elastisitas (memantul)
        
        space.add(self.body, self.shape)
        
        # Warna acak untuk visualisasi
        colors = [RED, GREEN, CYAN, YELLOW, MAGENTA, ORANGE]
        self.color = random.choice(colors)
    
    def draw(self, surface):
        """Render bola ke layar"""
        pos = int(self.body.position.x), int(self.body.position.y)
        
        # Bayangan (shadow effect)
        shadow_offset = 5
        pygame.draw.circle(surface, (0, 0, 0, 100), 
                          (pos[0] + shadow_offset, pos[1] + shadow_offset), 
                          self.radius)
        
        # Bola utama
        pygame.draw.circle(surface, self.color, pos, self.radius)
        
        # Border
        pygame.draw.circle(surface, WHITE, pos, self.radius, width=2)
        
        # Highlight (efek 3D sederhana)
        highlight_pos = (pos[0] - self.radius // 3, pos[1] - self.radius // 3)
        pygame.draw.circle(surface, (255, 255, 255, 150), 
                          highlight_pos, self.radius // 4)

# ============================================================
# 5. KELAS KOTAK (PHYSICS OBJECT — PERSEGI)
# ============================================================
class PhysicsBox:
    """Kotak yang mengikuti hukum fisika Pymunk"""
    
    def __init__(self, x, y, width=40, height=40):
        self.width = width
        self.height = height
        
        # Massa dan moment of inertia
        mass = 2.0
        moment = pymunk.moment_for_box(mass, (width, height))
        
        # Buat rigid body
        self.body = pymunk.Body(mass, moment)
        self.body.position = x, y
        
        # Rotasi awal acak
        self.body.angle = random.uniform(-0.3, 0.3)
        
        # Buat shape (persegi)
        self.shape = pymunk.Poly.create_box(self.body, (width, height))
        self.shape.friction = 0.6
        self.shape.restitution = 0.4
        
        space.add(self.body, self.shape)
        
        self.color = ORANGE
    
    def draw(self, surface):
        """Render kotak ke layar"""
        # Hitung vertices yang sudah dirotasi
        offset = (0, 0)
        verts = [v + offset for v in self.shape.vertices]
        
        # Transform ke posisi dunia
        transformed = [self.body.local_to_world(v) for v in verts]
        transformed_int = [(int(v[0]), int(v[1])) for v in transformed]
        
        if len(transformed_int) >= 3:
            pygame.draw.polygon(surface, self.color, transformed_int)
            pygame.draw.polygon(surface, WHITE, transformed_int, width=2)

# ============================================================
# 6. BUAT DINDAR / LANTAI (STATIC BODIES)
# ============================================================
def create_walls():
    """Buat dinding dan lantai sebagai static body"""
    wall_thickness = 10
    
    # Lantai
    floor = pymunk.Segment(
        space.static_body, 
        (50, HEIGHT - 40), 
        (WIDTH - 50, HEIGHT - 40), 
        wall_thickness
    )
    floor.friction = 0.8
    floor.restitution = 0.3
    
    # Dinding kiri
    left_wall = pymunk.Segment(
        space.static_body,
        (50, HEIGHT - 40),
        (50, 60),
        wall_thickness
    )
    left_wall.friction = 0.8
    
    # Dinding kanan
    right_wall = pymunk.Segment(
        space.static_body,
        (WIDTH - 50, HEIGHT - 40),
        (WIDTH - 50, 60),
        wall_thickness
    )
    right_wall.friction = 0.8
    
    # Platform tengah
    platform = pymunk.Segment(
        space.static_body,
        (200, HEIGHT // 2),
        (700, HEIGHT // 2),
        wall_thickness
    )
    platform.friction = 0.5
    platform.restitution = 0.3
    
    space.add(floor, left_wall, right_wall, platform)
    
    # Visualisasi dinding
    walls_visual = [
        ((50, HEIGHT - 40), (WIDTH - 50, HEIGHT - 40)),  # Lantai
        ((50, HEIGHT - 40), (50, 60)),                     # Kiri
        ((WIDTH - 50, HEIGHT - 40), (WIDTH - 50, 60)),    # Kanan
        ((200, HEIGHT // 2), (700, HEIGHT // 2)),          # Platform
    ]
    
    return walls_visual

walls = create_walls()
print("   🧱 Dinding dan platform dibuat")

# ============================================================
# 7. KELAS PLAYER DENGAN GRAVITASI SEDERHANA (tanpa Pymunk)
# ============================================================
class GravityPlayer:
    """Player dengan gravitasi sederhana (custom physics, tanpa engine)"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.size = 30
        self.speed = 5
        self.jump_force = -12
        self.gravity = 0.6
        self.on_ground = False
        self.color = CYAN
    
    def update(self, keys):
        """Update posisi dengan gravitasi"""
        # Horizontal movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -self.speed
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = self.speed
        else:
            self.vx *= 0.8  # Friction (perlambatan)
        
        # Jump
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and self.on_ground:
            self.vy = self.jump_force
            self.on_ground = False
        
        # Terapkan gravitasi
        self.vy += self.gravity
        
        # Update posisi
        self.x += self.vx
        self.y += self.vy
        
        # Ground collision (lantai)
        ground_y = HEIGHT - 40 - self.size
        if self.y >= ground_y:
            self.y = ground_y
            self.vy = 0
            self.on_ground = True
        
        # Platform collision
        platform_y = HEIGHT // 2 - self.size
        if 200 <= self.x <= 700 and self.y >= platform_y:
            if self.vy > 0:  # Hanya dari atas
                self.y = platform_y
                self.vy = 0
                self.on_ground = True
        
        # Batas kiri/kanan
        self.x = max(50 + self.size // 2, min(WIDTH - 50 - self.size // 2, self.x))
        
        # Batas atas
        self.y = max(60, self.y)
    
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
# 8. INISIALISASI OBJEK GAME
# ============================================================
player = GravityPlayer(WIDTH // 2, HEIGHT - 100)

# Buat beberapa bola dan kotak
balls = [PhysicsBall(random.randint(100, WIDTH - 100), random.randint(80, 300)) 
         for _ in range(5)]
boxes = [PhysicsBox(random.randint(100, WIDTH - 100), random.randint(80, 250)) 
         for _ in range(3)]

collision_count = 0
spawn_timer = 0

print(f"\n🎮 Demo Collision & Physics dimulai!")
print("   WASD / Arrow Keys → Gerakkan player")
print("   SPACE / UP        → Lompat")
print("   Klik Kiri         → Spawn bola baru")
print("   T                 → Toggle gravitasi ON/OFF")
print("   R                 → Reset semua objek")
print("   ESC               → Keluar\n")

# ============================================================
# 9. GAME LOOP UTAMA
# ============================================================
gravity_enabled = True
running = True

while running:
    # --- A. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            
            # Toggle gravitasi
            elif event.key == pygame.K_t:
                gravity_enabled = not gravity_enabled
                space.gravity = (0, 980) if gravity_enabled else (0, 0)
                status = "AKTIF" if gravity_enabled else "NONAKTIF"
                print(f"   🌍 Gravitasi: {status}")
            
            # Reset objek
            elif event.key == pygame.K_r:
                # Hapus semua bola dan kotak dari space
                for ball in balls:
                    space.remove(ball.body, ball.shape)
                for box in boxes:
                    space.remove(box.body, box.shape)
                balls = []
                boxes = []
                print("   🔄 Semua objek direset")
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Klik kiri — spawn bola baru
                mx, my = pygame.mouse.get_pos()
                if my > 60 and my < HEIGHT - 50:
                    balls.append(PhysicsBall(mx, my))
    
    # --- B. UPDATE LOGIC ---
    keys = pygame.key.get_pressed()
    player.update(keys)
    
    # Step physics simulation (Pymunk)
    if gravity_enabled:
        space.step(1 / 60)  # 60 FPS
    
    # Hapus objek yang keluar dari area
    for ball in balls[:]:
        if ball.body.position.x < -50 or ball.body.position.x > WIDTH + 50:
            space.remove(ball.body, ball.shape)
            balls.remove(ball)
    
    for box in boxes[:]:
        if box.body.position.x < -50 or box.body.position.x > WIDTH + 50:
            space.remove(box.body, box.shape)
            boxes.remove(box)
    
    # Spawn bola baru secara berkala (jika masih ada ruang)
    spawn_timer += 1
    if spawn_timer > 180 and len(balls) < 12:  # Setiap ~3 detik
        balls.append(PhysicsBall(
            random.randint(150, WIDTH - 150), 
            random.randint(80, 200)
        ))
        spawn_timer = 0
    
    # --- C. RENDER ---
    screen.fill(DARK_BG)
    
    # Panel atas (HUD)
    hud_height = 55
    pygame.draw.rect(screen, PANEL_BG, (0, 0, WIDTH, hud_height))
    pygame.draw.line(screen, (60, 60, 80), (0, hud_height), (WIDTH, hud_height))
    
    # Judul di HUD
    title = font_medium.render("🎮 Collision & Physics Demo", True, WHITE)
    screen.blit(title, (15, 12))
    
    # Status gravitasi
    grav_color = GREEN if gravity_enabled else RED
    grav_text = font_small.render(
        f"Gravitasi: {'ON' if gravity_enabled else 'OFF'} | "
        f"Bola: {len(balls)} | Kotak: {len(boxes)}", 
        True, grav_color
    )
    screen.blit(grav_text, (15, 35))
    
    # --- D. AREA GAME UTAMA ---
    # Gambar dinding dan platform
    for start, end in walls:
        pygame.draw.line(screen, GRAY, start, end, width=8)
    
    GRAY = (128, 128, 128)
    
    # Render semua objek physics
    player.draw(screen)
    for ball in balls:
        ball.draw(screen)
    for box in boxes:
        box.draw(screen)
    
    # --- E. PANEL BAWAH (INFO & KONTROL) ---
    panel_y = HEIGHT - 25
    
    pygame.draw.rect(screen, PANEL_BG, 
                    (0, panel_y, WIDTH, 25))
    
    info_text = font_tiny.render(
        "WASD/Arrows: Move | Space/Up: Jump | Click: Spawn Ball | T: Toggle Gravity | R: Reset | ESC: Quit",
        True, GRAY
    )
    screen.blit(info_text, (WIDTH // 2 - info_text.get_width() // 2, panel_y + 5))
    
    # FPS counter
    fps = clock.get_fps()
    fps_text = font_small.render(f"FPS: {fps:.1f}", True, GREEN)
    screen.blit(fps_text, (WIDTH - 100, HEIGHT - 45))
    
    # Update display dan kontrol FPS
    pygame.display.flip()
    clock.tick(60)

# ============================================================
# 10. CLEANUP
# ============================================================
pygame.quit()
print("\n✅ Demo Collision & Physics ditutup.")
