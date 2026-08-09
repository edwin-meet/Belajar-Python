"""
Langkah 5: Platformer Demo — Side-Scrolling Game Sederhana
=========================================================
Topik yang dipelajari:
  - Game lengkap menggabungkan semua konsep sebelumnya
  - Camera system (side-scrolling / viewport)
  - Tile-based level design
  - Player animation states (idle, run, jump, fall)
  - Enemy AI sederhana (patrol behavior)
  - Collectible items dan scoring
  - Game state management (menu → play → game over)

Jalankan script ini untuk memainkan platformer demo.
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
# 1. KONSTANTA DAN SETUP
# ============================================================
pygame.init()
print("✅ Pygame berhasil diinisialisasi!")

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
TILE_SIZE = 32
LEVEL_WIDTH = 200  # tiles
LEVEL_HEIGHT = 15  # tiles

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("🎮 Langkah 5: Platformer Demo")
clock = pygame.time.Clock()

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
GREEN = (40, 180, 80)
DARK_GREEN = (30, 140, 60)
RED = (220, 60, 60)
YELLOW = (255, 220, 50)
BROWN = (139, 90, 43)
DARK_BROWN = (100, 70, 30)
SKY_BLUE = (135, 206, 235)
CLOUD_WHITE = (240, 248, 255)
GOLD = (255, 215, 0)

# Font
font_large = pygame.font.Font(None, 64)
font_medium = pygame.font.Font(None, 36)
font_small = pygame.font.Font(None, 28)
font_tiny = pygame.font.Font(None, 20)

# ============================================================
# 2. LEVEL DATA (TILE-BASED)
# ============================================================
# Legend:
#   0 = kosong (udara)
#   1 = tanah (grass)
#   2 = batu (stone)
#   3 = platform kayu
#   4 = koin (collectible)
#   5 = musuh (enemy spawn)
#   9 = flag (finish line)

def generate_level():
    """Generate level secara prosedural"""
    level = [[0] * LEVEL_WIDTH for _ in range(LEVEL_HEIGHT)]
    
    # Lantai dasar (2 baris tanah)
    for x in range(LEVEL_WIDTH):
        level[13][x] = 1
        level[14][x] = 2
    
    # Bukit dan lembah
    for i in range(0, LEVEL_WIDTH - 10, random.randint(8, 20)):
        height = random.randint(1, 3)
        width = random.randint(5, 12)
        for x in range(i, min(i + width, LEVEL_WIDTH)):
            for h in range(height):
                if 13 - h >= 0:
                    level[13 - h][x] = 1
    
    # Platform mengambang
    for i in range(5, LEVEL_WIDTH - 5, random.randint(6, 15)):
        y = random.randint(7, 11)
        width = random.randint(3, 7)
        for x in range(i, min(i + width, LEVEL_WIDTH)):
            level[y][x] = 3
    
    # Koin di atas platform dan di udara
    for i in range(10, LEVEL_WIDTH - 5, random.randint(4, 8)):
        y = random.randint(5, 12)
        if level[y][i] == 0:
            level[y][i] = 4
    
    # Musuh di lantai
    for i in range(15, LEVEL_WIDTH - 10, random.randint(10, 20)):
        if level[12][i] == 0:
            level[12][i] = 5
    
    # Flag di akhir level
    level[10][LEVEL_WIDTH - 5] = 9
    
    return level

level_data = generate_level()
print(f"   🗺️  Level generated: {LEVEL_WIDTH}x{LEVEL_HEIGHT} tiles")

# ============================================================
# 3. CAMERA SYSTEM (VIEWPORT)
# ============================================================
class Camera:
    """Camera yang mengikuti player dengan smooth scrolling"""
    
    def __init__(self, width, height):
        self.x = 0
        self.y = 0
        self.width = width
        self.height = height
    
    def update(self, target_x, target_y):
        """Update posisi camera agar mengikuti target (player)"""
        # Target posisi camera (center player di layar)
        target_cam_x = target_x - self.width // 2
        target_cam_y = target_y - self.height // 2
        
        # Smooth follow (lerp)
        self.x += (target_cam_x - self.x) * 0.1
        self.y += (target_cam_y - self.y) * 0.1
        
        # Batasi camera agar tidak keluar level
        max_x = LEVEL_WIDTH * TILE_SIZE - self.width
        max_y = LEVEL_HEIGHT * TILE_SIZE - self.height
        self.x = max(0, min(max_x, self.x))
        self.y = max(0, min(max_y, self.y))
    
    def world_to_screen(self, wx, wy):
        """Konversi koordinat dunia ke koordinat layar"""
        return wx - self.x, wy - self.y
    
    def screen_to_world(self, sx, sy):
        """Konversi koordinat layar ke koordinat dunia"""
        return sx + self.x, sy + self.y

# ============================================================
# 4. KELAS PLAYER (PLATFORMER CHARACTER)
# ============================================================
class Player:
    """Player character dengan animasi dan physics platformer"""
    
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.width = 24
        self.height = 30
        self.vx = 0
        self.vy = 0
        
        # Movement parameters
        self.move_speed = 4
        self.jump_force = -11
        self.gravity = 0.55
        self.max_fall_speed = 12
        
        # State
        self.on_ground = False
        self.facing_right = True
        self.anim_frame = 0
        self.anim_timer = 0
        
        # Lives dan invincibility
        self.lives = 3
        self.invincible = False
        self.invincible_timer = 0
    
    def update(self, keys, level_data):
        """Update player physics dan collision"""
        # Horizontal movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -self.move_speed
            self.facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = self.move_speed
            self.facing_right = True
        else:
            self.vx *= 0.8  # Friction
        
        # Jump
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]) and self.on_ground:
            self.vy = self.jump_force
            self.on_ground = False
        
        # Terapkan gravitasi
        self.vy += self.gravity
        self.vy = min(self.vy, self.max_fall_speed)
        
        # Update posisi X dan cek collision
        self.x += self.vx
        self._check_collision_x(level_data)
        
        # Update posisi Y dan cek collision
        self.y += self.vy
        self.on_ground = False
        self._check_collision_y(level_data)
        
        # Animation update
        if abs(self.vx) > 0.5:
            self.anim_timer += abs(self.vx)
            if self.anim_timer > 8:
                self.anim_frame = (self.anim_frame + 1) % 4
                self.anim_timer = 0
        
        # Invincibility timer
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
        
        # Jangan jatuh keluar level
        if self.y > LEVEL_HEIGHT * TILE_SIZE:
            self.lives -= 1
            self.x = 100
            self.y = 100
            self.vy = 0
    
    def _check_collision_x(self, level_data):
        """Cek collision horizontal dengan tiles"""
        left = int(self.x) // TILE_SIZE
        right = int(self.x + self.width) // TILE_SIZE
        top = int(self.y) // TILE_SIZE
        bottom = int(self.y + self.height - 1) // TILE_SIZE
        
        for tx in range(left, right + 1):
            for ty in range(top, bottom + 1):
                if 0 <= tx < LEVEL_WIDTH and 0 <= ty < LEVEL_HEIGHT:
                    tile = level_data[ty][tx]
                    if tile in [1, 2]:  # Tanah dan batu
                        if self.vx > 0:
                            self.x = tx * TILE_SIZE - self.width
                        elif self.vx < 0:
                            self.x = (tx + 1) * TILE_SIZE
                        self.vx = 0
    
    def _check_collision_y(self, level_data):
        """Cek collision vertikal dengan tiles"""
        left = int(self.x) // TILE_SIZE
        right = int(self.x + self.width - 1) // TILE_SIZE
        top = int(self.y) // TILE_SIZE
        bottom = int(self.y + self.height) // TILE_SIZE
        
        for tx in range(left, right + 1):
            for ty in range(top, bottom + 1):
                if 0 <= tx < LEVEL_WIDTH and 0 <= ty < LEVEL_HEIGHT:
                    tile = level_data[ty][tx]
                    if tile in [1, 2, 3]:  # Tanah, batu, platform
                        if self.vy > 0:  # Jatuh ke bawah
                            self.y = ty * TILE_SIZE - self.height
                            self.vy = 0
                            self.on_ground = True
                        elif self.vy < 0:  # Pukul ke atas
                            self.y = (ty + 1) * TILE_SIZE
                            self.vy = 0
    
    def take_damage(self):
        """Terima damage"""
        if not self.invincible:
            self.lives -= 1
            self.invincible = True
            self.invincible_timer = 90  # 1.5 detik invincible
            self.vy = -6  # Knockback ke atas
    
    def draw(self, surface, camera):
        """Render player"""
        sx, sy = camera.world_to_screen(self.x, self.y)
        
        # Jangan render jika di luar layar
        if sx < -50 or sx > SCREEN_WIDTH + 50 or sy < -50 or sy > SCREEN_HEIGHT + 50:
            return
        
        # Blink saat invincible
        if self.invincible and (self.invincible_timer // 5) % 2 == 0:
            return
        
        # Body color berdasarkan animasi frame
        body_color = CYAN
        
        # Gambar body (persegi dengan rounded corners)
        rect = pygame.Rect(sx, sy, self.width, self.height)
        pygame.draw.rect(surface, body_color, rect, border_radius=4)
        pygame.draw.rect(surface, WHITE, rect, width=1, border_radius=4)
        
        # Mata (menunjukkan arah facing)
        eye_x = sx + 16 if self.facing_right else sx + 4
        pygame.draw.circle(surface, BLACK, (eye_x, sy + 8), 3)
        
        # Kaki animasi (berdasarkan frame)
        leg_offset = math.sin(self.anim_frame * math.pi / 2) * 3
        if self.on_ground and abs(self.vx) > 0.5:
            pygame.draw.rect(surface, body_color, 
                           (sx + 4, sy + self.height - 2, 6, 4), border_radius=1)
            pygame.draw.rect(surface, body_color, 
                           (sx + self.width - 10, sy + self.height - 2, 6, 4), border_radius=1)

# ============================================================
# 5. KELAS MUSUH (ENEMY AI — PATROL BEHAVIOR)
# ============================================================
class Enemy:
    """Musuh dengan patrol behavior sederhana"""
    
    def __init__(self, x, y):
        self.x = float(x * TILE_SIZE)
        self.y = float(y * TILE_SIZE)
        self.width = 28
        self.height = 26
        self.speed = 1.5
        self.direction = 1  # 1 = kanan, -1 = kiri
        self.anim_frame = 0
        self.patrol_range = 80  # Pixel patrol range
        self.start_x = self.x
    
    def update(self):
        """Update enemy AI (patrol)"""
        self.x += self.speed * self.direction
        
        # Balik arah jika keluar patrol range
        if abs(self.x - self.start_x) > self.patrol_range:
            self.direction *= 1
        
        # Animation
        self.anim_frame += 0.1
    
    def draw(self, surface, camera):
        """Render enemy"""
        sx, sy = camera.world_to_screen(self.x, self.y)
        
        if sx < -50 or sx > SCREEN_WIDTH + 50:
            return
        
        # Body (merah dengan efek pulse)
        pulse = math.sin(self.anim_frame) * 3
        body_size = self.width + pulse
        
        rect = pygame.Rect(
            sx + (self.width - body_size) // 2,
            sy + (self.height - body_size) // 2,
            body_size, body_size
        )
        pygame.draw.rect(surface, RED, rect, border_radius=6)
        pygame.draw.rect(surface, WHITE, rect, width=1, border_radius=6)
        
        # Mata marah
        eye_dir = self.direction * 3
        pygame.draw.circle(surface, BLACK, (sx + 8 + eye_dir, sy + 8), 3)
        pygame.draw.circle(surface, BLACK, (sx + self.width - 8 + eye_dir, sy + 8), 3)

# ============================================================
# 6. KELAS KOIN (COLLECTIBLE ITEM)
# ============================================================
class Coin:
    """Koin yang bisa dikumpulkan"""
    
    def __init__(self, x, y):
        self.x = float(x * TILE_SIZE + TILE_SIZE // 2)
        self.y = float(y * TILE_SIZE + TILE_SIZE // 2)
        self.radius = 8
        self.collected = False
        self.anim_timer = random.random() * math.pi * 2
    
    def update(self):
        """Animasi koin (rotasi/float effect)"""
        self.anim_timer += 0.05
    
    @property
    def visible_radius(self):
        """Radius yang berubah-ubah untuk efek rotasi 3D"""
        return self.radius * abs(math.cos(self.anim_timer))
    
    def draw(self, surface, camera):
        """Render koin"""
        if self.collected:
            return
        
        sx, sy = camera.world_to_screen(self.x, self.y)
        
        if sx < -50 or sx > SCREEN_WIDTH + 50:
            return
        
        # Koin emas dengan efek rotasi
        r = max(2, int(self.visible_radius))
        pygame.draw.circle(surface, GOLD, (int(sx), int(sy)), r)
        pygame.draw.circle(surface, YELLOW, (int(sx), int(sy)), r - 2)

# ============================================================
# 7. KELAS FLAG (FINISH LINE)
# ============================================================
class Flag:
    """Flag di akhir level"""
    
    def __init__(self, x, y):
        self.x = float(x * TILE_SIZE)
        self.y = float(y * TILE_SIZE)
        self.anim_timer = 0
    
    def update(self):
        self.anim_timer += 0.05
    
    def draw(self, surface, camera):
        """Render flag"""
        sx, sy = camera.world_to_screen(self.x, self.y)
        
        # Tiang
        pygame.draw.line(surface, GRAY, (sx + 16, sy), (sx + 16, sy - TILE_SIZE * 2), width=3)
        
        # Bendera (berkibar)
        wave = math.sin(self.anim_timer) * 5
        flag_points = [
            (sx + 16, sy - TILE_SIZE * 2),
            (sx + 30 + wave, sy - TILE_SIZE * 1.7),
            (sx + 16, sy - TILE_SIZE * 1.4),
        ]
        pygame.draw.polygon(surface, GREEN, flag_points)

# ============================================================
# 8. FUNGSI RENDER LEVEL
# ============================================================
GRAY = (128, 128, 128)

def draw_tile(surface, tile_type, sx, sy):
    """Render satu tile berdasarkan tipe"""
    if tile_type == 1:  # Tanah (grass)
        pygame.draw.rect(surface, GREEN, (sx, sy, TILE_SIZE, TILE_SIZE))
        pygame.draw.rect(surface, DARK_GREEN, (sx, sy + 4, TILE_SIZE, TILE_SIZE - 4))
        # Detail rumput di atas
        for i in range(0, TILE_SIZE, 8):
            pygame.draw.line(surface, GREEN, 
                           (sx + i, sy), (sx + i + 3, sy - 3), width=2)
    
    elif tile_type == 2:  # Batu (stone)
        pygame.draw.rect(surface, BROWN, (sx, sy, TILE_SIZE, TILE_SIZE))
        pygame.draw.rect(surface, DARK_BROWN, 
                        (sx + 2, sy + 2, TILE_SIZE - 4, TILE_SIZE - 4))
    
    elif tile_type == 3:  # Platform kayu
        pygame.draw.rect(surface, BROWN, (sx, sy, TILE_SIZE, TILE_SIZE // 2))
        pygame.draw.line(surface, DARK_BROWN, 
                        (sx, sy + TILE_SIZE // 2), 
                        (sx + TILE_SIZE, sy + TILE_SIZE // 2), width=1)

# ============================================================
# 9. FUNGSI PARSE LEVEL DATA
# ============================================================
def parse_level(level_data):
    """Parse level data dan buat objek game"""
    enemies = []
    coins = []
    flag = None
    
    for y in range(LEVEL_HEIGHT):
        for x in range(LEVEL_WIDTH):
            tile = level_data[y][x]
            
            if tile == 4:  # Koin
                coins.append(Coin(x, y))
                level_data[y][x] = 0  # Hapus dari level data
            
            elif tile == 5:  # Musuh
                enemies.append(Enemy(x, y))
                level_data[y][x] = 0
            
            elif tile == 9:  # Flag
                flag = Flag(x, y)
                level_data[y][x] = 0
    
    return enemies, coins, flag

# ============================================================
# 10. GAME STATE MANAGEMENT
# ============================================================
class GameState:
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    LEVEL_COMPLETE = "level_complete"

game_state = GameState.MENU
score = 0
lives = 3

# Setup game objects
player = Player(100, 300)
camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT)
enemies, coins, flag = parse_level(level_data)

print(f"   👾 Enemies: {len(enemies)}")
print(f"   🪙 Coins: {len(coins)}")
print(f"   🏁 Flag: {'Ya' if flag else 'Tidak'}\n")

print("🎮 Platformer Demo dimulai!")
print("   WASD / Arrow Keys → Gerakkan player")
print("   SPACE / UP        → Lompat")
print("   P                 → Pause/Resume")
print("   ESC               → Keluar\n")

# ============================================================
# 11. GAME LOOP UTAMA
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
            
            elif game_state == GameState.MENU:
                if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    game_state = GameState.PLAYING
            
            elif game_state == GameState.PLAYING:
                if event.key == pygame.K_p:
                    game_state = GameState.PAUSED
            
            elif game_state == GameState.PAUSED:
                if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                    game_state = GameState.PLAYING
            
            elif game_state in [GameState.GAME_OVER, GameState.LEVEL_COMPLETE]:
                if event.key == pygame.K_RETURN:
                    # Reset game
                    player = Player(100, 300)
                    enemies, coins, flag = parse_level(generate_level())
                    score = 0
                    game_state = GameState.PLAYING
    
    # --- B. UPDATE LOGIC (hanya saat playing) ---
    if game_state == GameState.PLAYING:
        keys = pygame.key.get_pressed()
        
        player.update(keys, level_data)
        camera.update(player.x + player.width // 2, 
                     player.y + player.height // 2)
        
        # Update enemies
        for enemy in enemies:
            enemy.update()
            
            # Cek collision dengan player
            if (player.x < enemy.x + enemy.width and
                player.x + player.width > enemy.x and
                player.y < enemy.y + enemy.height and
                player.y + player.height > enemy.y):
                
                # Player jatuh dari atas → musuh mati
                if player.vy > 0 and player.y < enemy.y:
                    enemies.remove(enemy)
                    score += 50
                    player.vy = -6  # Bounce
                else:
                    player.take_damage()
        
        # Update coins
        for coin in coins:
            coin.update()
            
            # Cek collision dengan player (circle-rect)
            dx = coin.x - (player.x + player.width // 2)
            dy = coin.y - (player.y + player.height // 2)
            dist = math.sqrt(dx * dx + dy * dy)
            
            if dist < coin.radius + max(player.width, player.height) // 2:
                coin.collected = True
                score += 10
        
        # Update flag
        if flag:
            flag.update()
            
            # Cek apakah player mencapai flag
            dx = (player.x + player.width // 2) - (flag.x + TILE_SIZE // 2)
            dy = (player.y + player.height // 2) - (flag.y + TILE_SIZE)
            if math.sqrt(dx * dx + dy * dy) < TILE_SIZE:
                game_state = GameState.LEVEL_COMPLETE
        
        # Cek game over
        if player.lives <= 0:
            game_state = GameState.GAME_OVER
    
    # --- C. RENDER ---
    screen.fill(SKY_BLUE)
    
    # Background clouds (parallax effect)
    for i in range(8):
        cx = (i * 150 - camera.x * 0.3) % (SCREEN_WIDTH + 200) - 100
        cy = 40 + (i % 3) * 50
        cloud_points = [
            (cx, cy), (cx + 30, cy - 15), 
            (cx + 60, cy), (cx + 90, cy - 10),
            (cx + 120, cy), (cx + 60, cy + 10)
        ]
        pygame.draw.polygon(surface=screen, color=CLOUD_WHITE, points=cloud_points)
    
    if game_state == GameState.MENU:
        # --- MENU SCREEN ---
        screen.fill((30, 30, 50))
        
        title = font_large.render("🎮 Platformer Demo", True, WHITE)
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 100))
        
        subtitle = font_medium.render(
            "Tekan ENTER atau SPACE untuk mulai", 
            True, CYAN
        )
        screen.blit(subtitle, 
                   (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 250))
        
        info = font_small.render(
            "WASD/Arrows: Move | Space/Up: Jump | P: Pause",
            True, GRAY
        )
        screen.blit(info, 
                   (SCREEN_WIDTH // 2 - info.get_width() // 2, 320))
        
    elif game_state in [GameState.PLAYING, GameState.PAUSED]:
        # --- GAME SCREEN ---
        # Render tiles yang terlihat di viewport
        start_tx = max(0, int(camera.x // TILE_SIZE) - 1)
        end_tx = min(LEVEL_WIDTH, int((camera.x + camera.width) // TILE_SIZE) + 2)
        start_ty = max(0, int(camera.y // TILE_SIZE) - 1)
        end_ty = min(LEVEL_HEIGHT, int((camera.y + camera.height) // TILE_SIZE) + 2)
        
        for ty in range(start_ty, end_ty):
            for tx in range(start_tx, end_tx):
                tile = level_data[ty][tx]
                if tile > 0:
                    sx = tx * TILE_SIZE - int(camera.x)
                    sy = ty * TILE_SIZE - int(camera.y)
                    draw_tile(screen, tile, sx, sy)
        
        # Render game objects
        for coin in coins:
            coin.draw(screen, camera)
        for enemy in enemies:
            enemy.draw(screen, camera)
        if flag:
            flag.draw(screen, camera)
        player.draw(screen, camera)
        
        # HUD ( Heads-Up Display )
        pygame.draw.rect(screen, (0, 0, 0, 150), 
                        (0, 0, SCREEN_WIDTH, 45))
        
        score_text = font_small.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (15, 12))
        
        lives_text = font_small.render(f"Lives: {'❤️' * player.lives}", 
                                       True, RED)
        screen.blit(lives_text, (SCREEN_WIDTH - 150, 12))
        
        # Pause overlay
        if game_state == GameState.PAUSED:
            pygame.draw.rect(screen, (0, 0, 0, 180), 
                           (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
            pause_text = font_large.render("⏸️ PAUSED", True, WHITE)
            screen.blit(pause_text, 
                       (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, 
                        SCREEN_HEIGHT // 2 - 50))
            resume_text = font_medium.render(
                "Tekan P untuk lanjut", True, CYAN)
            screen.blit(resume_text, 
                       (SCREEN_WIDTH // 2 - resume_text.get_width() // 2, 
                        SCREEN_HEIGHT // 2 + 20))
    
    elif game_state == GameState.GAME_OVER:
        # --- GAME OVER SCREEN ---
        pygame.draw.rect(screen, (0, 0, 0, 200), 
                        (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        go_text = font_large.render("GAME OVER", True, RED)
        screen.blit(go_text, 
                   (SCREEN_WIDTH // 2 - go_text.get_width() // 2, 150))
        
        final_score = font_medium.render(
            f"Score: {score}", True, WHITE)
        screen.blit(final_score, 
                   (SCREEN_WIDTH // 2 - final_score.get_width() // 2, 230))
        
        retry_text = font_small.render(
            "Tekan ENTER untuk main lagi", True, CYAN)
        screen.blit(retry_text, 
                   (SCREEN_WIDTH // 2 - retry_text.get_width() // 2, 300))
    
    elif game_state == GameState.LEVEL_COMPLETE:
        # --- LEVEL COMPLETE SCREEN ---
        pygame.draw.rect(screen, (0, 0, 0, 200), 
                        (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        complete_text = font_large.render("🏁 LEVEL COMPLETE!", True, GREEN)
        screen.blit(complete_text, 
                   (SCREEN_WIDTH // 2 - complete_text.get_width() // 2, 150))
        
        final_score = font_medium.render(
            f"Final Score: {score}", True, YELLOW)
        screen.blit(final_score, 
                   (SCREEN_WIDTH // 2 - final_score.get_width() // 2, 230))
        
        retry_text = font_small.render(
            "Tekan ENTER untuk main lagi", True, CYAN)
        screen.blit(retry_text, 
                   (SCREEN_WIDTH // 2 - retry_text.get_width() // 2, 300))
    
    # FPS counter
    fps = clock.get_fps()
    fps_text = font_tiny.render(f"FPS: {fps:.1f}", True, WHITE)
    screen.blit(fps_text, (SCREEN_WIDTH - 75, SCREEN_HEIGHT - 25))
    
    # Update display dan kontrol FPS
    pygame.display.flip()
    clock.tick(60)

# ============================================================
# 12. CLEANUP
# ============================================================
pygame.quit()
print(f"\n🏁 Game berakhir! Score akhir: {score}")
print("✅ Platformer Demo ditutup.")
