# 🎮 Panduan Python Game Development

## Ekosistem Python untuk Pengembangan Game

Python memang bukan bahasa utama untuk game AAA (biasanya C++/C#), tapi sangat populer untuk **prototyping**, **indie games**, dan **edukasi**. Panduan ini mencakup seluruh ekosistem dari dasar hingga lanjutan.

---

## 📋 Daftar Isi

1. [Game Engines & Frameworks](#-game-engines--frameworks)
2. [Graphics & Rendering](#-graphics--rendering)
3. [Audio & Input](#-audio--input)
4. [Physics & Simulation](#-physics--simulation)
5. [Online & Multiplayer](#-online--multiplayer)
6. [Game AI & Pathfinding](#-game-ai--pathfinding)
7. [Tools & Utilities](#-tools--utilities)
8. [Pola Desain Game (Design Patterns)](#-pola-desain-game-design-patterns)
9. [Procedural Generation](#-procedural-generation)
10. [Asset Management](#-asset-management)

---

## 🎮 Game Engines & Frameworks

### Pygame — Library Klasik untuk 2D Game
**Install:** `pip install pygame`

Pygame adalah library paling populer untuk belajar game development di Python. Cocok untuk:
- Game loop dasar (update → render → event handling)
- Sprite rendering dan animasi
- Collision detection sederhana
- Audio playback

```python
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Game loop utama
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Update logic
    # Render graphics
    pygame.display.flip()
    clock.tick(60)  # 60 FPS
pygame.quit()
```

### Arcade — Framework Modern Berbasis OpenGL
**Install:** `pip install arcade`

Arcade lebih modern daripada Pygame:
- Rendering berbasis OpenGL (lebih cepat, GPU-accelerated)
- Sprite management built-in
- Tilemap support
- Physics engine terintegrasi

```python
import arcade

class Game(arcade.Window):
    def __init__(self):
        super().__init__(800, 600, "Arcade Game")
    
    def on_draw(self):
        arcade.start_render()
        arcade.draw_circle_filled(400, 300, 50, arcade.color.RED)

Game()
arcade.run()
```

### Panda3D — Engine 3D Open-Source
**Install:** `pip install panda3d`

Panda3D dipakai Disney untuk beberapa game. Fitur:
- Rendering 3D lengkap (shaders, lighting, shadows)
- Physics engine (Bullet physics terintegrasi)
- Audio 3D spatial
- Network support

```python
from direct.showbase.ShowBase import ShowBase

class MyApp(ShowBase):
    def __init__(self):
        super().__init__()
        self.render.set_antialias(AntialiasType.M_sample_8)
        # Load model, setup camera, dll.

app = MyApp()
app.run()
```

### Ren'Py — Engine Visual Novel
**Install:** [Download dari renpy.org](https://www.renpy.org/)

Spesialis untuk visual novel:
- Script-based storytelling
- Character sprites dan backgrounds
- Dialogue system built-in
- Save/load system

---

## 🖼️ Graphics & Rendering

### PyOpenGL — Binding ke OpenGL
**Install:** `pip install PyOpenGL`

Akses langsung ke OpenGL API:
```python
from OpenGL.GL import *
from OpenGL.GLU import *
glClearColor(0.0, 0.0, 0.0, 1.0)
glClear(GL_COLOR_BUFFER_BIT)
```

### ModernGL — Wrapper Sederhana untuk OpenGL
**Install:** `pip install modern-gl`

Lebih Pythonic daripada PyOpenGL:
- Shader management lebih mudah
- Buffer objects (VBO/VAO) yang intuitif
- Texture loading sederhana

### Teknik Rendering Penting

#### Sprite Batching
Mengurangi draw call dengan menggabungkan sprite yang menggunakan texture sama:
```python
# Pygame sprite group (batching otomatis)
all_sprites = pygame.sprite.Group()
player = PlayerSprite()
all_sprites.add(player)
all_sprites.update()  # update semua sprite
all_sprites.draw(screen)  # render semua sekaligus
```

#### Particle Systems
Efek visual seperti ledakan, asap, api:
```python
class ParticleSystem:
    def __init__(self):
        self.particles = []
    
    def emit(self, x, y, count=10):
        for _ in range(count):
            self.particles.append(Particle(x, y))
    
    def update(self):
        self.particles = [p for p in self.particles if p.alive()]
```

#### Tilemap Systems
Untuk game berbasis grid (RPG, platformer):
- **pytmx** — integrasi dengan Tiled Map Editor
- **arcade.tilemap** — built-in di Arcade framework

---

## 🎵 Audio & Input

### Audio Playback

#### Pygame.mixer (Sederhana)
```python
import pygame.mixer
pygame.mixer.init()

# Load dan play musik latar
music = pygame.mixer.music.load("background.mp3")
pygame.mixer.music.play(-1)  # loop infinite

# Sound effect
sfx = pygame.mixer.Sound("explosion.wav")
sfx.play()
```

#### PyAudio (Lebih Kompleks)
**Install:** `pip install pyaudio`
- Input/output audio real-time
- Audio processing dan analisis
- Microphone capture

### Input Handling

#### Keyboard & Mouse (Pygame)
```python
# Keyboard state
keys = pygame.key.get_pressed()
if keys[pygame.K_LEFT]:
    player.move_left()

# Mouse position dan click
mx, my = pygame.mouse.get_pos()
clicked, _ = pygame.mouse.get_pressed()
```

#### Joystick/Gamepad (Library `inputs`)
**Install:** `pip install inputs`
```python
import inputs
for event in inputs.get_gamepad():
    if event.ev_type == 'EV_ABS':
        print(f"Stick: {event.code} = {event.state}")
```

---

## 🧩 Physics & Simulation

### PyBox2D — Physics Engine 2D (Berbasis Box2D)
**Install:** `pip install pybox2d`

Physics engine profesional:
- Rigid body dynamics
- Collision detection akurat
- Joint dan constraint
- Gravity simulation

```python
import box2d
world = box2d.b2World(gravity=(0, -9.81))
body = world.CreateDynamicBody(position=(0, 10))
circle = body.CreateFixture(shape=box2d.b2CircleShape(radius=1))
```

### Pymunk — Wrapper Chipmunk Physics (Lebih Mudah)
**Install:** `pip install pymunk`

Lebih Pythonic daripada PyBox2D:
- API yang lebih sederhana
- Integrasi mudah dengan Pygame/Arcade
- Cocok untuk game indie

```python
import pymunk
space = pymunk.Space()
space.gravity = 0, 980
body = pymunk.Body(1, 1666)
shape = pymunk.Circle(body, 20)
space.add(body, shape)
space.step(1/60)
```

---

## 🌐 Online & Multiplayer

### Twisted — Networking Library
**Install:** `pip install twisted`

Framework async untuk networking:
- TCP/UDP server dan client
- Protocol definition
- Connection management

```python
from twisted.internet import protocol, reactor

class GameProtocol(protocol.Protocol):
    def dataReceived(self, data):
        # Handle game state update
        self.transport.write(b"ack")

reactor.listenTCP(8000, protocol.Factory.forProtocol(GameProtocol))
reactor.run()
```

### WebSockets — Komunikasi Real-Time
**Install:** `pip install websockets`

Komunikasi dua arah real-time:
- Latency rendah
- Cocok untuk multiplayer game browser-based
- Mudah diintegrasikan dengan frontend JavaScript

---

## 🧠 Game AI & Pathfinding

### A* (A-Star) Pathfinding
Algoritma pathfinding paling populer untuk game 2D grid:
- Cari jalur terpendek dari titik A ke B
- Hindari obstacle
- Gunakan heuristic (Manhattan, Euclidean distance)

```python
import heapq

def a_star(grid, start, goal):
    open_set = [(0, start)]
    came_from = {}
    g_score = {start: 0}
    
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            return reconstruct_path(came_from, current)
        
        for neighbor in get_neighbors(current, grid):
            tentative_g = g_score[current] + 1
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f, neighbor))
```

### NPC Behavior — Finite State Machine (FSM)
```python
class NPCState:
    def enter(self): pass
    def update(self): pass
    def exit(self): pass

class IdleState(NPCState):
    def update(self):
        # Tunggu atau patrol
        pass

class ChaseState(NPCState):
    def update(self):
        # Kejar player
        pass

class FSM:
    def __init__(self):
        self.current_state = None
    
    def change_state(self, new_state):
        if self.current_state:
            self.current_state.exit()
        self.current_state = new_state
        self.current_state.enter()
```

### Behavior Tree (Lebih Kompleks dari FSM)
Untuk AI yang lebih canggih:
- Selector → coba child secara berurutan
- Sequence → eksekusi semua child harus sukses
- Condition → cek kondisi tertentu

---

## 📦 Tools & Utilities

### NumPy/Pandas untuk Game Simulation
```python
import numpy as np

# Simulasi partikel massal
positions = np.random.rand(1000, 2) * 800
velocities = np.random.randn(1000, 2) * 5
positions += velocities  # update semua sekaligus (vectorized)
```

### PyInstaller — Packaging Game jadi Executable
**Install:** `pip install pyinstaller`
```bash
# Buat executable dari script Python
pyinstaller --onefile --windowed game.py
```

### Asset Management Tips
- **Sprite Sheets** → gabungkan banyak sprite dalam 1 file (reduce draw calls)
- **Texture Atlases** → sama seperti sprite sheets tapi untuk 3D
- **Sound Pooling** → preload sound effects yang sering dipakai
- **Lazy Loading** → load asset hanya saat dibutuhkan

---

## 🎨 Pola Desain Game (Design Patterns)

### Entity Component System (ECS)
Pola arsitektur modern untuk game:
```python
class Component:
    pass

class Position(Component):
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Velocity(Component):
    def __init__(self, vx, vy):
        self.vx = vx
        self.vy = vy

class Entity:
    def __init__(self):
        self.components = {}
    
    def add(self, component):
        self.components[type(component)] = component
    
    def get(self, component_type):
        return self.components.get(component_type)
```

### Object Pooling
Hindari alokasi memori berulang:
```python
class ObjectPool:
    def __init__(self, factory, size=100):
        self.pool = [factory() for _ in range(size)]
    
    def acquire(self):
        return self.pool.pop() if self.pool else None
    
    def release(self, obj):
        self.pool.append(obj)

# Contoh: bullet pool
bullet_pool = ObjectPool(lambda: Bullet())
```

### Game State Machine (Menu → Play → Pause → Game Over)
```python
class GameStateMachine:
    def __init__(self):
        self.states = {}
        self.current = None
    
    def add_state(self, name, state):
        self.states[name] = state
    
    def change_state(self, name):
        if self.current:
            self.current.exit()
        self.current = self.states[name]
        self.current.enter()
    
    def update(self):
        if self.current:
            self.current.update()
```

---

## 🏗️ Procedural Generation

### Perlin/Simplex Noise untuk Terrain & Dungeon
**Install:** `pip install noise` (Perlin noise) atau `pip install simplex-noise`

```python
from noise import pnoise2
import numpy as np

# Generate terrain map 100x100
terrain = np.zeros((100, 100))
for y in range(100):
    for x in range(100):
        terrain[y][x] = pnoise2(x/20, y/20, octaves=4)

# Terrain types berdasarkan height
WATER = 0
SAND = 1
GRASS = 2
MOUNTAIN = 3

def get_terrain_type(height):
    if height < -0.3: return WATER
    elif height < 0: return SAND
    elif height < 0.5: return GRASS
    else: return MOUNTAIN
```

### Dungeon Generation (BSP / Random Walk)
- **BSP (Binary Space Partitioning)** → divide ruangan secara rekursif
- **Random Walk** → NPC berjalan acak, carve path di dinding
- **Cellular Automata** → simulasi sel untuk cave generation

---

## 📸 Pixel Art & Asset Tools

### Rekomendasi Tools
| Tool | Tipe | Keterangan |
|------|------|------------|
| **LibreSprite** | Gratis/Open Source | Editor pixel art (fork dari Aseprite) |
| **Aseprite** | Berbayar (~$20) | Standar industri untuk pixel art |
| **Piskel** | Online/Gratis | Browser-based pixel art editor |
| **Boson** | Gratis | Pixel art dengan animasi timeline |

### Tips Asset Management di Pygame
```python
# Load semua asset sekali saat startup
ASSETS = {
    "player_idle": pygame.image.load("assets/player_idle.png"),
    "player_run": [pygame.image.load(f"assets/run_{i}.png") for i in range(4)],
    "bg_music": pygame.mixer.music.load("assets/bgm.mp3"),
}

# Gunakan dictionary untuk lookup cepat
def get_sprite(name, frame=0):
    asset = ASSETS[name]
    return asset[frame] if isinstance(asset, list) else asset
```

---

## 🗺️ Peta Pembelajaran (Learning Path)

### Langkah 1: Pygame Basics → window, sprite, event loop
→ File: `01_pygame_basics.py`  
**Pelajari:** Inisialisasi Pygame, game loop, rendering dasar, event handling

### Langkah 2: Input & Controls → keyboard, mouse, joystick
→ File: `02_input_controls.py`  
**Pelajari:** Keyboard polling, mouse tracking, joystick/gamepad support

### Langkah 3: Collision & Physics → deteksi tabrakan, gravitasi sederhana
→ File: `03_collision_physics.py`  
**Pelajari:** AABB collision, circle collision, gravity simulation, Pymunk basics

### Langkah 4: Audio → musik & sound effect
→ File: `04_audio_system.py`  
**Pelajari:** pygame.mixer, music playback, SFX management, volume control

### Langkah 5: Platformer Demo → side-scrolling game sederhana
→ File: `05_platformer_demo.py`  
**Pelajari:** Game lengkap menggabungkan semua konsep sebelumnya

### Langkah 6: Arcade Framework → alternatif modern untuk 2D
→ File: `06_arcade_framework.py`  
**Pelajari:** Arcade window, sprite management, tilemap, physics engine built-in

### Langkah 7: Panda3D → render 3D dasar
→ File: `07_panda3d_3d.py`  
**Pelajari:** Scene graph, camera control, lighting, model loading

### Langkah 8: Game AI → pathfinding (A*), NPC behavior
→ File: `08_game_ai_pathfinding.py`  
**Pelajari:** A* algorithm, FSM untuk NPC, behavior tree dasar

---

## 🛠️ Instalasi Dependencies

```bash
# Core game development
pip install pygame arcade panda3d

# Physics engines
pip install pymunk pybox2d

# Procedural generation
pip install noise simplex-noise

# Audio (opsional)
pip install pyaudio

# Packaging
pip install pyinstaller

# Graphics (opsional untuk advanced rendering)
pip install PyOpenGL modern-gl

# Input handling
pip install inputs

# Networking (untuk multiplayer)
pip install twisted websockets
```

---

## 💡 Tips Belajar Game Development dengan Python

1. **Mulai dari yang sederhana** → Pong, Snake, Tetris sebelum game kompleks
2. **Gunakan sprite sheet tools** → Aseprite/LibreSprite untuk asset
3. **Pelajari game loop** → update() → render() → event handling
4. **Implement collision detection** → AABB (Axis-Aligned Bounding Box) dulu
5. **Tambahkan audio** → musik latar + sound effect meningkatkan immersion
6. **Eksperimen dengan physics** → Pymunk lebih mudah daripada PyBox2D untuk pemula
7. **Pelajari design patterns** → ECS, Object Pooling, State Machine
8. **Deploy game-mu** → PyInstaller untuk buat executable

---

> 📝 *Panduan ini mencakup 8 langkah pembelajaran dari Pygame basics hingga Game AI. Setiap langkah memiliki file demo yang bisa dijalankan langsung. Selamat belajar dan selamat membuat game! 🎮*
