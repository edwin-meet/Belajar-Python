# 🎮 Game Development — Python

## Deskripsi Track

Track ini mengajarkan pengembangan game menggunakan Python, dari dasar Pygame hingga AI pathfinding dan rendering 3D.

---

## 📋 Daftar Isi

| File | Topik | Deskripsi |
|------|-------|-----------|
| [PANDUAN-GAME-DEV.md](PANDUAN-GAME-DEV.md) | Panduan Lengkap | Ekosistem game development Python |
| [01_pygame_basics.py](01_pygame_basics.py) | Pygame Basics | Window, sprite, event loop, FPS counter |
| [02_input_controls.py](02_input_controls.py) | Input & Controls | Keyboard, mouse, joystick/gamepad |
| [03_collision_physics.py](03_collision_physics.py) | Collision & Physics | AABB/circle collision, gravitasi, Pymunk |
| [04_audio_system.py](04_audio_system.py) | Audio System | Musik, sound effect, audio visualizer |
| [05_platformer_demo.py](05_platformer_demo.py) | Platformer Demo | Side-scrolling game lengkap |
| [06_arcade_framework.py](06_arcade_framework.py) | Arcade Framework | Alternatif modern untuk 2D game |
| [07_panda3d_3d.py](07_panda3d_3d.py) | Panda3D 3D | Rendering 3D, lighting, animation |
| [08_game_ai_pathfinding.py](08_game_ai_pathfinding.py) | Game AI | A* pathfinding, NPC FSM behavior |

---

## 🗺️ Peta Pembelajaran (Learning Path)

### Langkah 1: Pygame Basics → window, sprite, event loop
→ File: [`01_pygame_basics.py`](01_pygame_basics.py)  
**Pelajari:** Inisialisasi Pygame, game loop utama, rendering bentuk dan teks, sprite movement dengan keyboard, FPS counter

### Langkah 2: Input & Controls → keyboard, mouse, joystick
→ File: [`02_input_controls.py`](02_input_controls.py)  
**Pelajari:** Keyboard polling (get_pressed), event-based input, mouse tracking dan klik, joystick/gamepad detection, analog stick deadzone

### Langkah 3: Collision & Physics → deteksi tabrakan, gravitasi sederhana
→ File: [`03_collision_physics.py`](03_collision_physics.py)  
**Pelajari:** AABB collision (Axis-Aligned Bounding Box), circle-circle collision, Pymunk physics engine, rigid body dynamics, gravity simulation

### Langkah 4: Audio → musik & sound effect
→ File: [`04_audio_system.py`](04_audio_system.py)  
**Pelajari:** pygame.mixer setup, generate sound effects programatik, music playback, volume control, audio visualizer

### Langkah 5: Platformer Demo → side-scrolling game sederhana
→ File: [`05_platformer_demo.py`](05_platformer_demo.py)  
**Pelajari:** Game lengkap menggabungkan semua konsep — camera system (viewport), tile-based level, player animation states, enemy AI patrol, collectible items, scoring, game state management

### Langkah 6: Arcade Framework → alternatif modern untuk 2D
→ File: [`06_arcade_framework.py`](06_arcade_framework.py)  
**Pelajari:** Arcade window setup, sprite lists dan collision detection built-in, physics engine platforming, particle effects, camera system

### Langkah 7: Panda3D → render 3D dasar
→ File: [`07_panda3d_3d.py`](07_panda3d_3d.py)  
**Pelajari:** Scene graph dan rendering pipeline, lighting (ambient, directional, point), primitive shapes (box, sphere, cylinder, cone, torus), camera orbit control, animation loop

### Langkah 8: Game AI → pathfinding (A*), NPC behavior
→ File: [`08_game_ai_pathfinding.py`](08_game_ai_pathfinding.py)  
**Pelajari:** Algoritma A* pathfinding lengkap dengan heuristic function, Finite State Machine (FSM) untuk NPC AI, enemy states (Idle → Patrol → Chase → Attack), grid-based map navigation

---

## 🛠️ Instalasi Dependencies

```bash
# Core game development
pip install pygame arcade panda3d

# Physics engine
pip install pymunk

# Opsional: advanced features
pip install pyaudio inputs  # Audio dan input handling
pip install noise simplex-noise  # Procedural generation
pip install pyinstaller  # Packaging game jadi executable
```

---

## 🎮 Cara Menjalankan

### Demo Interaktif (Pygame)
```bash
# Langkah 1-5, 8: Pygame-based demos
python 01_pygame_basics.py
python 02_input_controls.py
python 03_collision_physics.py
python 04_audio_system.py
python 05_platformer_demo.py
python 08_game_ai_pathfinding.py

# Langkah 6: Arcade framework
python 06_arcade_framework.py

# Langkah 7: Panda3D (3D rendering)
python 07_panda3d_3d.py
```

### Kontrol Umum
| Tombol | Fungsi |
|--------|--------|
| WASD / Arrow Keys | Gerakkan player |
| SPACE / UP | Lompat |
| Mouse Click | Interaksi (tembak, spawn objek) |
| ESC | Keluar dari game |

---

## 📚 Topik yang Dicakup

| Kategori | Detail | File Terkait |
|----------|--------|-------------|
| **Game Loop** | Update → Render → Event handling | 01, 02-08 |
| **Sprite Rendering** | Shape drawing, animation frames | 01, 05, 06 |
| **Input Handling** | Keyboard, mouse, joystick/gamepad | 02 |
| **Collision Detection** | AABB, circle-circle, tile-based | 03, 05 |
| **Physics Engine** | Pymunk (gravity, rigid body) | 03 |
| **Audio System** | Music playback, SFX management | 04 |
| **Camera System** | Side-scrolling viewport | 05, 06 |
| **Tilemap/Level Design** | Grid-based level generation | 05, 08 |
| **Game State Machine** | Menu → Play → Pause → Game Over | 05 |
| **Arcade Framework** | Sprite lists, built-in physics | 06 |
| **3D Rendering** | Scene graph, lighting, primitives | 07 |
| **Pathfinding (A*)** | Heuristic search, grid navigation | 08 |
| **NPC AI (FSM)** | State machine behavior system | 08 |

---

> 📝 *Track Game Development mencakup 8 langkah pembelajaran dari Pygame basics hingga Game AI. Setiap langkah memiliki file demo yang bisa dijalankan langsung. Selamat belajar dan selamat membuat game! 🎮*
