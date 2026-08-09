"""
Langkah 6: Arcade Framework — Alternatif Modern untuk 2D Game
============================================================
Topik yang dipelajari:
  - Inisialisasi window dengan Arcade
  - Sprite management (sprite lists, collision)
  - Tilemap dan level design
  - Physics engine built-in (gravity, walls)
  - Camera system di Arcade
  - Drawing primitives dan text rendering

Jalankan script ini untuk melihat demo interaktif.
Tekan ESC atau klik tombol close untuk keluar.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    import arcade
except ImportError:
    print("Arcade tidak terinstall. Jalankan: pip install arcade")
    sys.exit(1)

import random
import math

# ============================================================
# 1. KONSTANTA DAN SETUP
# ============================================================
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
TITLE = "🎮 Langkah 6: Arcade Framework Demo"
TILE_SIZE = 40
SCALING = 1.0

print("✅ Arcade framework berhasil diinisialisasi!")
print(f"   Screen: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")

# ============================================================
# 2. KELAS PLAYER SPRITE (Custom Sprite)
# ============================================================
class PlayerSprite(arcade.Sprite):
    """Player sprite dengan animasi dan physics"""
    
    def __init__(self):
        super().__init__()
        
        # Buat sprite dari shape (lingkaran)
        arcade.draw_circle_filled(0, 0, 15, arcade.color.CYAN)
        self.center_x = 100
        self.center_y = 150
        
        # Movement parameters
        self.move_speed = 200  # Pixel per detik
        self.jump_force = 450
        self.gravity_constant = 1200
        
        # Animation
        self.frame = 0
    
    def update(self, delta_time):
        """Update setiap frame"""
        super().update(delta_time)
        self.frame += delta_time

# ============================================================
# 3. KELAS COIN SPRITE (Collectible Item)
# ============================================================
class CoinSprite(arcade.Sprite):
    """Koin yang bisa dikumpulkan dengan animasi rotasi"""
    
    def __init__(self, center_x, center_y):
        super().__init__()
        
        # Buat sprite dari shape (lingkaran emas)
        self.center_x = center_x
        self.center_y = center_y
        
        # Animasi parameter
        self.angle = 0
        self.change_angle = 90
    
    def update(self, delta_time):
        """Rotasi animasi"""
        super().update(delta_time)
        self.angle += self.change_angle * delta_time

# ============================================================
# 4. KELAS ENEMY SPRITE (Enemy dengan Patrol AI)
# ============================================================
class EnemySprite(arcade.Sprite):
    """Musuh yang patrol kiri-kanan"""
    
    def __init__(self, center_x, center_y, left_bound, right_bound):
        super().__init__()
        
        self.center_x = center_x
        self.center_y = center_y
        
        # Patrol bounds
        self.left_bound = left_bound
        self.right_bound = right_bound
        
        # Movement
        self.change_x = 100
        self.speed = 80
    
    def update(self, delta_time):
        """Update patrol movement"""
        super().update(delta_time)
        
        self.center_x += self.change_x * delta_time
        
        # Balik arah jika mencapai batas
        if self.center_x <= self.left_bound:
            self.change_x *= -1
        elif self.center_x >= self.right_bound:
            self.change_x *= -1

# ============================================================
# 5. KELAS PARTICLE EFFECT (Efek Visual)
# ============================================================
class ParticleEffect(arcade.Sprite):
    """Particle effect untuk visual feedback"""
    
    def __init__(self, center_x, center_y, color=arcade.color.YELLOW):
        super().__init__()
        
        self.center_x = center_x
        self.center_y = center_y
        
        # Random velocity (ledakan ke segala arah)
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(50, 200)
        self.change_x = math.cos(angle) * speed
        self.change_y = math.sin(angle) * speed
        
        # Lifetime
        self.lifespan = random.uniform(0.3, 1.0)
        self.age = 0
        
        self.color = color
    
    def update(self, delta_time):
        """Update posisi dan umur particle"""
        super().update(delta_time)
        
        self.center_x += self.change_x * delta_time
        self.center_y += self.change_y * delta_time
        self.age += delta_time

# ============================================================
# 6. KELAS GAME WINDOW (Main Game Class)
# ============================================================
class GameWindow(arcade.Window):
    """Window utama game — mengelola semua aspek game"""
    
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, TITLE)
        
        # Set background color
        arcade.set_background_color(arcade.color.DARK_BLUE_GRAY)
        
        # Score dan lives
        self.score = 0
        self.lives = 3
        
        # Sprite lists (untuk rendering dan collision efisien)
        self.all_sprites = None
        self.walls = None
        self.coins = None
        self.enemies = None
        self.particles = None
        
        # Player
        self.player_sprite = None
        
        # Physics engine (Arcade built-in)
        self.physics_engine = None
        
        # Camera system
        self.camera = arcade.Camera(self.width, self.height)
        
        # Sound effects (Arcade built-in)
        self.coin_sound = None
        self.jump_sound = None
    
    def setup(self):
        """Setup game objects dan level"""
        print("\n🎮 Setup game...")
        
        # --- Player ---
        self.player_sprite = PlayerSprite()
        self.all_sprites = arcade.SpriteList()
        self.all_sprites.append(self.player_sprite)
        
        # --- Walls (Platform dan lantai) ---
        self.walls = arcade.SpriteList()
        
        # Lantai
        for x in range(0, 2000, TILE_SIZE):
            wall = arcade.Sprite()
            wall.center_x = x + TILE_SIZE // 2
            wall.center_y = TILE_SIZE // 2
            self.walls.append(wall)
        
        # Platform mengambang
        platforms = [
            (200, 150, 4), (450, 250, 3), (700, 350, 5),
            (900, 200, 3), (1100, 400, 4), (1400, 300, 6),
        ]
        
        for px, py, pw in platforms:
            for i in range(pw):
                wall = arcade.Sprite()
                wall.center_x = px + i * TILE_SIZE + TILE_SIZE // 2
                wall.center_y = py + TILE_SIZE // 2
                self.walls.append(wall)
        
        # --- Coins (Collectibles) ---
        self.coins = arcade.SpriteList()
        
        coin_positions = [
            (150, 200), (300, 200), (500, 300), (750, 400),
            (950, 250), (1150, 450), (1450, 350), (1600, 350),
        ]
        
        for cx, cy in coin_positions:
            coin = CoinSprite(cx, cy)
            self.coins.append(coin)
            self.all_sprites.append(coin)
        
        # --- Enemies ---
        self.enemies = arcade.SpriteList()
        
        enemy_data = [
            (300, 120, 150, 450),   # (x, y, left_bound, right_bound)
            (700, 120, 600, 850),
            (1100, 450, 1000, 1300),
        ]
        
        for ex, ey, lb, rb in enemy_data:
            enemy = EnemySprite(ex, ey, lb, rb)
            self.enemies.append(enemy)
            self.all_sprites.append(enemy)
        
        # --- Particles (kosong di awal) ---
        self.particles = arcade.SpriteList()
        
        # --- Physics Engine ---
        self.physics_engine = arcade.PhysicsEnginePlatforming(
            self.player_sprite,
            walls=self.walls,
            gravity_constant=800
        )
        
        print(f"   🧱 Walls: {len(self.walls)}")
        print(f"   🪙 Coins: {len(self.coins)}")
        print(f"   👾 Enemies: {len(self.enemies)}")
    
    def on_key_press(self, key, modifiers):
        """Handle keyboard press"""
        # Jump (Space atau Up)
        if key == arcade.key.SPACE or key == arcade.key.UP:
            if self.physics_engine.can_jump():
                self.player_sprite.center_y += 5
                self.player_sprite.change_y = self.player_sprite.jump_force
        
        # Movement kiri/kanan (diatur di on_key_release untuk smooth movement)
    
    def on_key_release(self, key, modifiers):
        """Handle keyboard release"""
        if key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = 0
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = 0
    
    def on_key_pressed(self, key, modifiers):
        """Handle continuous key press untuk movement"""
        if key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = -self.player_sprite.move_speed
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = self.player_sprite.move_speed
    
    def update(self, delta_time):
        """Update semua game objects"""
        # Update player dan physics
        self.physics_engine.update()
        
        # Update coins (animasi)
        for coin in self.coins:
            coin.update(delta_time)
        
        # Update enemies
        for enemy in self.enemies:
            enemy.update(delta_time)
        
        # Update particles
        dead_particles = []
        for p in self.particles:
            p.update(delta_time)
            if p.age > p.lifespan:
                dead_particles.append(p)
        
        for p in dead_particles:
            self.particles.remove(p)
        
        # --- Collision Detection ---
        # Player vs Coins
        coins_hit = arcade.check_for_collision_with_list(
            self.player_sprite, self.coins
        )
        
        for coin in coins_hit:
            coin.kill()  # Hapus coin dari sprite list
            self.score += 10
            
            # Spawn particles (efek visual)
            for _ in range(8):
                particle = ParticleEffect(
                    coin.center_x, coin.center_y, 
                    arcade.color.GOLDEN_ROD
                )
                self.particles.append(particle)
        
        # Player vs Enemies
        enemies_hit = arcade.check_for_collision_with_list(
            self.player_sprite, self.enemies
        )
        
        for enemy in enemies_hit:
            # Cek apakah player jatuh dari atas (seperti Mario)
            if self.player_sprite.change_y < 0:
                enemy.kill()
                self.score += 50
                self.player_sprite.change_y = 200  # Bounce
            else:
                self.lives -= 1
        
        # Update camera agar mengikuti player
        target_x = self.player_sprite.center_x - self.width // 2
        target_y = self.player_sprite.center_y - self.height // 2
        self.camera.move_to((target_x, target_y))
    
    def on_draw(self):
        """Render semua objek ke layar"""
        # Clear screen
        self.clear()
        
        # Activate camera
        self.camera.use()
        
        # --- Draw Walls (platforms) ---
        for wall in self.walls:
            arcade.draw_rectangle_filled(
                wall.center_x, wall.center_y,
                TILE_SIZE, TILE_SIZE,
                arcade.color.DARK_GREEN
            )
            arcade.draw_rectangle_outline(
                wall.center_x, wall.center_y,
                TILE_SIZE, TILE_SIZE,
                arcade.color.GREEN, width=2
            )
        
        # --- Draw Coins ---
        for coin in self.coins:
            arcade.draw_circle_filled(
                coin.center_x, coin.center_y, 10,
                arcade.color.GOLDEN_ROD
            )
            arcade.draw_circle_outline(
                coin.center_x, coin.center_y, 10,
                arcade.color.YELLOW, width=2
            )
        
        # --- Draw Enemies ---
        for enemy in self.enemies:
            # Body (merah)
            arcade.draw_rectangle_filled(
                enemy.center_x, enemy.center_y,
                30, 30,
                arcade.color.DARK_RED
            )
            arcade.draw_rectangle_outline(
                enemy.center_x, enemy.center_y,
                30, 30,
                arcade.color.WHITE, width=2
            )
            
            # Mata (menunjukkan arah)
            eye_dir = 1 if enemy.change_x > 0 else -1
            arcade.draw_circle_filled(
                enemy.center_x + 5 * eye_dir, enemy.center_y + 5,
                4, arcade.color.WHITE
            )
        
        # --- Draw Player ---
        player = self.player_sprite
        arcade.draw_circle_filled(
            player.center_x, player.center_y, 15,
            arcade.color.CYAN
        )
        arcade.draw_circle_outline(
            player.center_x, player.center_y, 15,
            arcade.color.WHITE, width=2
        )
        
        # --- Draw Particles ---
        for p in self.particles:
            alpha = 1.0 - (p.age / p.lifespan) if p.lifespan > 0 else 1.0
            size = max(1, 5 * alpha)
            arcade.draw_circle_filled(p.center_x, p.center_y, size, p.color)
        
        # --- HUD (Heads-Up Display) ---
        # Jangan gunakan camera untuk HUD (agar selalu di posisi tetap)
        self.camera.stop()
        
        # Score
        arcade.draw_text(
            f"Score: {self.score}",
            20, SCREEN_HEIGHT - 40,
            arcade.color.WHITE, font_size=24
        )
        
        # Lives
        lives_text = "❤️" * max(0, self.lives) + "🖤" * (3 - max(0, self.lives))
        arcade.draw_text(
            f"Lives: {lives_text}",
            SCREEN_WIDTH - 250, SCREEN_HEIGHT - 40,
            arcade.color.WHITE, font_size=24
        )
        
        # Controls info
        arcade.draw_text(
            "A/D or ←/→: Move | Space/↑: Jump | ESC: Quit",
            SCREEN_WIDTH // 2 - 180, 15,
            arcade.color.GRAY, font_size=14
        )

# ============================================================
# 7. JALANKAN GAME
# ============================================================
print("\n🎮 Arcade Framework Demo dimulai!")
print("   A/D atau ←/→ → Gerakkan player")
print("   SPACE / ↑    → Lompat")
print("   ESC          → Keluar\n")

window = GameWindow()
window.setup()
arcade.run()

print("\n✅ Arcade Framework Demo ditutup.")
