"""
Langkah 8: Game AI — Pathfinding (A*), NPC Behavior
==================================================
Topik yang dipelajari:
  - A* (A-Star) pathfinding algorithm
  - Heuristic functions (Manhattan, Euclidean distance)
  - Grid-based map dengan obstacle
  - NPC behavior menggunakan Finite State Machine (FSM)
  - Enemy states: Idle → Patrol → Chase → Attack
  - Visualisasi path dan AI decision-making

Jalankan script ini untuk melihat demo interaktif.
Klik kiri pada grid → Set target pathfinding
Tekan ESC atau klik tombol close untuk keluar.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    import pygame
except ImportError:
    print("Pygame tidak terinstall. Jalankan: pip install pygame")
    sys.exit(1)

import heapq
import math
import random

# ============================================================
# 1. KONSTANTA DAN SETUP
# ============================================================
pygame.init()
print("✅ Pygame berhasil diinisialisasi!")

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 650
TILE_SIZE = 30
GRID_COLS = 24
GRID_ROWS = 17

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("🎮 Langkah 8: Game AI — Pathfinding & NPC")
clock = pygame.time.Clock()

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
GREEN = (40, 180, 80)
RED = (220, 60, 60)
YELLOW = (255, 220, 50)
ORANGE = (255, 165, 0)
DARK_BG = (25, 25, 40)
PANEL_BG = (35, 35, 55)
WALL_COLOR = (80, 80, 100)
PATH_COLOR = (0, 200, 150)
OPEN_SET_COLOR = (40, 60, 80)
CLOSED_SET_COLOR = (30, 50, 70)

# Font
font_large = pygame.font.Font(None, 48)
font_medium = pygame.font.Font(None, 32)
font_small = pygame.font.Font(None, 24)
font_tiny = pygame.font.Font(None, 16)

# ============================================================
# 2. MAP DATA (Grid dengan Obstacle)
# ============================================================
def generate_map():
    """Generate map dengan obstacle secara prosedural"""
    grid = [[0] * GRID_COLS for _ in range(GRID_ROWS)]
    
    # Dinding di tepi
    for x in range(GRID_COLS):
        grid[0][x] = 1
        grid[GRID_ROWS - 1][x] = 1
    for y in range(GRID_ROWS):
        grid[y][0] = 1
        grid[y][GRID_COLS - 1] = 1
    
    # Obstacle acak (dinding dalam)
    for _ in range(40):
        x = random.randint(2, GRID_COLS - 3)
        y = random.randint(2, GRID_ROWS - 3)
        grid[y][x] = 1
        
        # Buat cluster obstacle (bukan satu-satu)
        if random.random() > 0.5:
            for dx, dy in [(1, 0), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 < nx < GRID_COLS - 1 and 0 < ny < GRID_ROWS - 1:
                    grid[ny][nx] = 1
    
    return grid

game_map = generate_map()
print(f"   🗺️  Map generated: {GRID_COLS}x{GRID_ROWS}")

# ============================================================
# 3. A* PATHFINDING ALGORITHM
# ============================================================
class AStarPathfinder:
    """
    Implementasi algoritma A* (A-Star) Pathfinding
    
    A* adalah algoritma pathfinding yang efisien untuk mencari 
    jalur terpendek dari titik awal ke tujuan.
    
    Cara kerja:
    1. Mulai dari titik awal, tambahkan ke open set
    2. Pilih node dengan biaya total (f = g + h) terkecil
    3. Untuk setiap neighbor yang valid:
       - Hitung g_score (biaya dari start ke neighbor)
       - Hitung h_score (heuristic: estimasi biaya ke goal)
       - f_score = g_score + h_score
    4. Ulangi sampai mencapai tujuan atau open set kosong
    
    Heuristic yang digunakan:
    - Manhattan distance: |dx| + |dy| (grid-based movement)
    - Euclidean distance: sqrt(dx² + dy²) (diagonal allowed)
    """
    
    def __init__(self, grid):
        self.grid = grid
        self.open_set = []  # Node yang akan diperiksa
        self.closed_set = set()  # Node yang sudah diperiksa
        self.came_from = {}  # Untuk reconstruct path
        self.g_score = {}  # Biaya dari start ke node
        self.f_score = {}  # Total biaya (g + h)
        
        # Visualisasi
        self.open_nodes = []
        self.closed_nodes = []
    
    def heuristic(self, a, b):
        """
        Heuristic function: Manhattan distance
        
        Manhattan distance cocok untuk grid-based movement 
        (hanya bisa bergerak atas/bawah/kiri/kanan).
        
        Untuk diagonal movement, gunakan Euclidean distance.
        """
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def get_neighbors(self, node):
        """Dapatkan semua neighbor yang valid (bukan obstacle)"""
        x, y = node
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Atas, Bawah, Kiri, Kanan
        
        neighbors = []
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Cek bounds dan obstacle
            if (0 <= nx < GRID_COLS and 
                0 <= ny < GRID_ROWS and 
                self.grid[ny][nx] == 0):
                neighbors.append((nx, ny))
        
        return neighbors
    
    def find_path(self, start, goal):
        """
        Cari path dari start ke goal menggunakan A*
        
        Args:
            start: Tuple (x, y) posisi awal
            goal: Tuple (x, y) posisi tujuan
        
        Returns:
            List of (x, y) tuples — path dari start ke goal
            Empty list jika tidak ada path yang valid
        """
        # Reset state
        self.open_set = []
        self.closed_set = set()
        self.came_from = {}
        self.g_score = {start: 0}
        self.f_score = {start: self.heuristic(start, goal)}
        self.open_nodes = []
        self.closed_nodes = []
        
        # Push start node ke open set
        heapq.heappush(self.open_set, (self.f_score[start], start))
        self.open_nodes.append(start)
        
        iterations = 0
        max_iterations = GRID_COLS * GRID_ROWS
        
        while self.open_set and iterations < max_iterations:
            iterations += 1
            
            # Pop node dengan f_score terkecil
            _, current = heapq.heappop(self.open_set)
            
            if current == goal:
                return self._reconstruct_path()
            
            # Pindahkan dari open set ke closed set
            self.open_nodes.remove(current)
            self.closed_set.add(current)
            self.closed_nodes.append(current)
            
            # Periksa semua neighbor
            for neighbor in self.get_neighbors(current):
                if neighbor in self.closed_set:
                    continue
                
                # Hitung g_score untuk neighbor
                tentative_g = self.g_score[current] + 1
                
                if (neighbor not in self.g_score or 
                    tentative_g < self.g_score[neighbor]):
                    # Update path ke neighbor
                    self.came_from[neighbor] = current
                    self.g_score[neighbor] = tentative_g
                    self.f_score[neighbor] = (tentative_g + 
                                             self.heuristic(neighbor, goal))
                    
                    if neighbor not in [n for _, n in self.open_set]:
                        heapq.heappush(self.open_set, 
                                      (self.f_score[neighbor], neighbor))
                        self.open_nodes.append(neighbor)
        
        return []  # Tidak ada path yang valid
    
    def _reconstruct_path(self):
        """Rekonstruksi path dari goal kembali ke start"""
        current = list(self.came_from.keys())[-1] if self.came_from else None
        
        # Cari goal di came_from
        for node, parent in self.came_from.items():
            if node == list(self.came_from.keys())[-1]:
                break
        
        # Reconstruct dari goal ke start
        path = []
        current = [k for k, v in self.came_from.items()][-1]
        
        while current in self.came_from:
            path.append(current)
            current = self.came_from[current]
        
        return list(reversed(path))

# ============================================================
# 4. FINITE STATE MACHINE (FSM) UNTUK NPC BEHAVIOR
# ============================================================
class NPCState:
    """Base class untuk state NPC"""
    
    name = "base"
    color = WHITE
    
    def enter(self, npc):
        """Dipanggil saat masuk ke state ini"""
        pass
    
    def update(self, npc, dt):
        """Update logic setiap frame"""
        return None  # Return state baru jika perlu change state
    
    def exit(self, npc):
        """Dipanggil saat keluar dari state ini"""
        pass
    
    def on_event(self, npc, event):
        """Handle event (opsional)"""
        return None

class IdleState(NPCState):
    """State: NPC diam / menunggu"""
    name = "IDLE"
    color = CYAN
    
    def __init__(self, duration=2.0):
        self.duration = duration
        self.timer = 0
    
    def enter(self, npc):
        self.timer = 0
        npc.message = "😴 Idle"
    
    def update(self, npc, dt):
        self.timer += dt
        
        # Jika player terlihat → Chase state
        if npc._detect_player():
            return ChaseState()
        
        # Setelah idle cukup lama → Patrol state
        if self.timer > self.duration:
            return PatrolState()
        
        return None

class PatrolState(NPCState):
    """State: NPC patrol area secara acak"""
    name = "PATROL"
    color = GREEN
    
    def __init__(self):
        self.patrol_timer = 0
        self.patrol_duration = 3.0
    
    def enter(self, npc):
        # Pilih target patrol acak
        npc.message = "🚶 Patrol"
        
        while True:
            tx = random.randint(2, GRID_COLS - 3)
            ty = random.randint(2, GRID_ROWS - 3)
            if game_map[ty][tx] == 0:
                npc.patrol_target = (tx, ty)
                break
        
        # Cari path ke patrol target
        npc._find_path_to(npc.patrol_target)
    
    def update(self, npc, dt):
        self.patrol_timer += dt
        
        # Jika player terlihat → Chase state
        if npc._detect_player():
            return ChaseState()
        
        # Jika sudah sampai patrol target atau waktu habis
        if npc._at_target() or self.patrol_timer > self.patrol_duration:
            return IdleState(duration=random.uniform(1.0, 3.0))
        
        return None

class ChaseState(NPCState):
    """State: NPC mengejar player"""
    name = "CHASE"
    color = ORANGE
    
    def enter(self, npc):
        npc.message = "👀 Chase!"
    
    def update(self, npc, dt):
        # Update path ke player setiap beberapa frame
        if npc.path_timer <= 0:
            npc._find_path_to((npc.player_x, npc.player_y))
            npc.path_timer = 5
        
        npc.path_timer -= 1
        
        # Jika sudah dekat dengan player → Attack state
        if npc._near_player():
            return AttackState()
        
        # Jika player tidak terlihat lagi → Patrol state
        if not npc._detect_player():
            return IdleState(duration=1.0)
        
        return None

class AttackState(NPCState):
    """State: NPC menyerang player"""
    name = "ATTACK"
    color = RED
    
    def __init__(self, duration=1.0):
        self.duration = duration
        self.timer = 0
    
    def enter(self, npc):
        self.timer = 0
        npc.message = "⚔️ Attack!"
    
    def update(self, npc, dt):
        self.timer += dt
        
        # Setelah attack selesai → Chase atau Idle
        if self.timer > self.duration:
            if npc._detect_player():
                return ChaseState()
            else:
                return PatrolState()
        
        return None

# ============================================================
# 5. KELAS NPC (NON-PLAYER CHARACTER)
# ============================================================
class NPC:
    """NPC dengan FSM-based AI"""
    
    def __init__(self, x, y):
        self.grid_x = x
        self.grid_y = y
        self.pixel_x = float(x * TILE_SIZE + TILE_SIZE // 2)
        self.pixel_y = float(y * TILE_SIZE + TILE_SIZE // 2)
        
        # Target movement
        self.target_pixel_x = self.pixel_x
        self.target_pixel_y = self.pixel_y
        self.move_speed = 100  # Pixel per detik
        
        # Pathfinding
        self.path = []
        self.path_index = 0
        self.path_timer = 0
        
        # FSM
        self.fsm = FSM()
        self.fsm.change_state(IdleState())
        
        # Detection range
        self.detection_range = 5  # Tiles
        self.attack_range = 1.5  # Tiles
        
        # Message untuk debug display
        self.message = "😴 Idle"
    
    @property
    def player_x(self):
        return int(player.pixel_x // TILE_SIZE)
    
    @property
    def player_y(self):
        return int(player.pixel_y // TILE_SIZE)
    
    def _detect_player(self):
        """Cek apakah player terlihat (dalam detection range)"""
        dx = abs(self.grid_x - self.player_x)
        dy = abs(self.grid_y - self.player_y)
        return dx <= self.detection_range and dy <= self.detection_range
    
    def _near_player(self):
        """Cek apakah player dekat (untuk attack)"""
        dx = abs(self.pixel_x - player.pixel_x) / TILE_SIZE
        dy = abs(self.pixel_y - player.pixel_y) / TILE_SIZE
        return math.sqrt(dx * dx + dy * dy) < self.attack_range
    
    def _at_target(self):
        """Cek apakah sudah sampai target"""
        return (abs(self.pixel_x - self.target_pixel_x) < 5 and 
                abs(self.pixel_y - self.target_pixel_y) < 5)
    
    def _find_path_to(self, goal):
        """Cari path ke tujuan menggunakan A*"""
        start = (self.grid_x, self.grid_y)
        
        # Clamp goal ke dalam grid
        gx = max(1, min(GRID_COLS - 2, goal[0]))
        gy = max(1, min(GRID_ROWS - 2, goal[1]))
        
        pathfinder = AStarPathfinder(game_map)
        self.path = pathfinder.find_path(start, (gx, gy))
        self.path_index = 0
        
        if self.path:
            next_tile = self.path[0]
            self.target_pixel_x = next_tile[0] * TILE_SIZE + TILE_SIZE // 2
            self.target_pixel_y = next_tile[1] * TILE_SIZE + TILE_SIZE // 2
    
    def update(self, dt):
        """Update NPC: movement dan FSM"""
        # Update FSM
        new_state = self.fsm.update(dt)
        
        # Movement (lerp ke target pixel position)
        dx = self.target_pixel_x - self.pixel_x
        dy = self.target_pixel_y - self.pixel_y
        dist = max(1, math.sqrt(dx * dx + dy * dy))
        
        move_amount = min(self.move_speed * dt, dist)
        self.pixel_x += (dx / dist) * move_amount
        self.pixel_y += (dy / dist) * move_amount
        
        # Update grid position
        self.grid_x = int(self.pixel_x // TILE_SIZE)
        self.grid_y = int(self.pixel_y // TILE_SIZE)
        
        # Jika sudah sampai target, lanjut ke path berikutnya
        if self._at_target() and self.path_index < len(self.path):
            self.path_index += 1
            if self.path_index < len(self.path):
                next_tile = self.path[self.path_index]
                self.target_pixel_x = (next_tile[0] * TILE_SIZE + 
                                      TILE_SIZE // 2)
                self.target_pixel_y = (next_tile[1] * TILE_SIZE + 
                                      TILE_SIZE // 2)
    
    def draw(self, surface):
        """Render NPC"""
        # Body
        state_color = self.fsm.current_state.color if self.fsm.current_state else WHITE
        
        rect = pygame.Rect(
            int(self.pixel_x - 10),
            int(self.pixel_y - 10),
            20, 20
        )
        pygame.draw.rect(surface, state_color, rect, border_radius=4)
        pygame.draw.rect(surface, WHITE, rect, width=1, border_radius=4)

# ============================================================
# 6. KELAS FSM (FINITE STATE MACHINE)
# ============================================================
class FSM:
    """Finite State Machine untuk NPC AI"""
    
    def __init__(self):
        self.current_state = None
    
    def change_state(self, new_state):
        """Ganti state"""
        if self.current_state:
            self.current_state.exit(None)
        self.current_state = new_state
        self.current_state.enter(None)
    
    def update(self, dt):
        """Update FSM — cek apakah perlu ganti state"""
        if self.current_state:
            new_state = self.current_state.update(None, dt)
            if new_state:
                self.change_state(new_state)
                return new_state.name
        return None

# ============================================================
# 7. KELAS PLAYER (Sederhana — Bisa Digerakkan dengan Mouse)
# ============================================================
class Player:
    """Player yang bisa diklik untuk memindahkan posisi"""
    
    def __init__(self, x, y):
        self.pixel_x = float(x * TILE_SIZE + TILE_SIZE // 2)
        self.pixel_y = float(y * TILE_SIZE + TILE_SIZE // 2)
        self.target_pixel_x = self.pixel_x
        self.target_pixel_y = self.pixel_y
        self.move_speed = 150
    
    def set_target(self, tx, ty):
        """Set target posisi (dari klik mouse)"""
        # Clamp ke dalam grid yang valid
        gx = max(1, min(GRID_COLS - 2, tx))
        gy = max(1, min(GRID_ROWS - 2, ty))
        
        if game_map[gy][gx] == 0:
            self.target_pixel_x = gx * TILE_SIZE + TILE_SIZE // 2
            self.target_pixel_y = gy * TILE_SIZE + TILE_SIZE // 2
    
    def update(self, dt):
        """Update movement"""
        dx = self.target_pixel_x - self.pixel_x
        dy = self.target_pixel_y - self.pixel_y
        dist = max(1, math.sqrt(dx * dx + dy * dy))
        
        if dist > 5:
            move_amount = min(self.move_speed * dt, dist)
            self.pixel_x += (dx / dist) * move_amount
            self.pixel_y += (dy / dist) * move_amount
    
    def draw(self, surface):
        """Render player"""
        rect = pygame.Rect(
            int(self.pixel_x - 12),
            int(self.pixel_y - 12),
            24, 24
        )
        pygame.draw.rect(surface, CYAN, rect, border_radius=5)
        pygame.draw.rect(surface, WHITE, rect, width=2, border_radius=5)

# ============================================================
# 8. INISIALISASI OBJEK GAME
# ============================================================
player = Player(3, 3)
npcs = [NPC(random.randint(GRID_COLS // 2, GRID_COLS - 3), 
            random.randint(GRID_ROWS // 2, GRID_ROWS - 3)) for _ in range(3)]

pathfinder_debug = AStarPathfinder(game_map)
current_path = []
show_pathfinding = True

print(f"\n🎮 Demo Game AI dimulai!")
print("   Klik Kiri       → Set target player (A* pathfinding)")
print("   P               → Toggle pathfinding visualization")
print("   R               → Reset NPC positions")
print("   ESC             → Keluar\n")

# ============================================================
# 9. GAME LOOP UTAMA
# ============================================================
running = True
hud_height = 50

while running:
    dt = clock.tick(60) / 1000.0  # Delta time dalam detik
    
    # --- A. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            
            elif event.key == pygame.K_p:
                show_pathfinding = not show_pathfinding
                print(f"   🔍 Pathfinding viz: {'ON' if show_pathfinding else 'OFF'}")
            
            elif event.key == pygame.K_r:
                for npc in npcs:
                    npc.grid_x = random.randint(GRID_COLS // 2, GRID_COLS - 3)
                    npc.grid_y = random.randint(GRID_ROWS // 2, GRID_ROWS - 3)
                    npc.pixel_x = npc.grid_x * TILE_SIZE + TILE_SIZE // 2
                    npc.pixel_y = npc.grid_y * TILE_SIZE + TILE_SIZE // 2
                print("   🔄 NPC positions reset")
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Klik kiri
                mx, my = pygame.mouse.get_pos()
                
                # Konversi mouse position ke grid coordinate
                gx = (mx - 20) // TILE_SIZE
                gy = (my - hud_height) // TILE_SIZE
                
                player.set_target(gx, gy)
                
                # Cari path menggunakan A*
                start_x = int(player.pixel_x // TILE_SIZE)
                start_y = int(player.pixel_y // TILE_SIZE)
                
                if game_map[gy][gx] == 0:
                    pathfinder_debug = AStarPathfinder(game_map)
                    current_path = pathfinder_debug.find_path(
                        (start_x, start_y), (gx, gy)
                    )
    
    # --- B. UPDATE LOGIC ---
    player.update(dt)
    
    for npc in npcs:
        npc.update(dt)
    
    # --- C. RENDER ---
    screen.fill(DARK_BG)
    
    # Panel atas (HUD)
    pygame.draw.rect(screen, PANEL_BG, (0, 0, SCREEN_WIDTH, hud_height))
    pygame.draw.line(screen, (60, 60, 80), 
                    (0, hud_height), (SCREEN_WIDTH, hud_height))
    
    # Judul di HUD
    title = font_medium.render("🎮 Game AI — Pathfinding & NPC Behavior", True, WHITE)
    screen.blit(title, (15, 8))
    
    # Info state NPC di HUD
    npc_states = " | ".join([f"NPC{i+1}: {npc.message}" for i, npc in enumerate(npcs)])
    status_text = font_tiny.render(npc_states, True, CYAN)
    screen.blit(status_text, (15, 32))
    
    # --- D. RENDER GRID MAP ---
    offset_x = 20
    offset_y = hud_height
    
    for y in range(GRID_ROWS):
        for x in range(GRID_COLS):
            sx = offset_x + x * TILE_SIZE
            sy = offset_y + y * TILE_SIZE
            
            if game_map[y][x] == 1:
                # Obstacle (dinding)
                pygame.draw.rect(screen, WALL_COLOR, 
                               (sx, sy, TILE_SIZE, TILE_SIZE))
                pygame.draw.rect(screen, (60, 60, 80), 
                               (sx, sy, TILE_SIZE, TILE_SIZE), width=1)
            else:
                # Empty tile
                pygame.draw.rect(screen, (30, 30, 45), 
                               (sx, sy, TILE_SIZE, TILE_SIZE))
    
    # --- E. RENDER PATHFINDING VISUALIZATION ---
    if show_pathfinding and current_path:
        for px, py in current_path:
            sx = offset_x + px * TILE_SIZE
            sy = offset_y + py * TILE_SIZE
            pygame.draw.rect(screen, PATH_COLOR, 
                           (sx + 2, sy + 2, TILE_SIZE - 4, TILE_SIZE - 4))
    
    # --- F. RENDER GAME OBJECTS ---
    player.draw(screen)
    for npc in npcs:
        npc.draw(screen)
    
    # --- G. PANEL BAWAH (INFO & LEGEND) ---
    panel_y = hud_height + GRID_ROWS * TILE_SIZE + 5
    
    pygame.draw.rect(screen, PANEL_BG, 
                    (0, panel_y, SCREEN_WIDTH, SCREEN_HEIGHT - panel_y))
    
    # Legend
    legend_items = [
        ("🟦", "Player"),
        ("🟩", "NPC Patrol"),
        ("🟧", "NPC Chase"),
        ("🔴", "NPC Attack"),
        ("🟢", "Path A*"),
        ("⬛", "Obstacle"),
    ]
    
    for i, (icon, label) in enumerate(legend_items):
        col = i % 3
        row = i // 3
        
        lx = 20 + col * 280
        ly = panel_y + 15 + row * 20
        
        legend_text = font_tiny.render(f"{icon} {label}", True, GRAY)
        screen.blit(legend_text, (lx, ly))
    
    # FSM info di kanan bawah
    fsm_info_x = SCREEN_WIDTH - 300
    fsm_title = font_tiny.render("FSM States:", True, WHITE)
    screen.blit(fsm_title, (fsm_info_x, panel_y + 10))
    
    states_info = [
        "Idle → Patrol (diam lalu patroli)",
        "Patrol → Chase (lihat player)",
        "Chase → Attack (dekat player)",
        "Attack → Idle/Chase (selesai attack)",
    ]
    
    for i, info in enumerate(states_info):
        state_text = font_tiny.render(info, True, GRAY)
        screen.blit(state_text, (fsm_info_x, panel_y + 30 + i * 16))
    
    # FPS counter
    fps = clock.get_fps()
    fps_text = font_small.render(f"FPS: {fps:.1f}", True, GREEN)
    screen.blit(fps_text, (SCREEN_WIDTH - 90, SCREEN_HEIGHT - 25))
    
    # Update display dan kontrol FPS
    pygame.display.flip()

# ============================================================
# 10. CLEANUP
# ============================================================
pygame.quit()
print("\n✅ Demo Game AI ditutup.")
