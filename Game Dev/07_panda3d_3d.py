"""
Langkah 7: Panda3D — Render 3D Dasar
====================================
Topik yang dipelajari:
  - Inisialisasi scene dan camera di Panda3D
  - Lighting (ambient, directional, point light)
  - Primitive shapes (box, sphere, cylinder)
  - Texture mapping dan material properties
  - Camera control (orbit dengan mouse)
  - Animation loop sederhana

Jalankan script ini untuk melihat demo interaktif.
Klik kiri + drag → Orbit camera
Scroll wheel     → Zoom in/out
ESC              → Keluar
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

try:
    from direct.showbase.ShowBase import ShowBase
    from panda3d.core import (
        PointLight, DirectionalLight, AmbientLight,
        Texture, Material, LVectorBase,
        NodePath, Vec3, Vec4,
        Filename, TextNode
    )
    import math
except ImportError:
    print("Panda3D tidak terinstall. Jalankan: pip install panda3d")
    sys.exit(1)

# ============================================================
# 1. KELAS UTAMA — EXTEND DARI ShowBase
# ============================================================
class MyApp(ShowBase):
    """Aplikasi Panda3D utama"""
    
    def __init__(self):
        super().__init__()
        
        print("✅ Panda3D berhasil diinisialisasi!")
        self.setup_scene()
        self.setup_lighting()
        self.create_objects()
        self.setup_camera_control()
        self.setup_ui()
        self.start_animation()
    
    # ----------------------------------------------------------
    # 2. SETUP SCENE (Background dan Environment)
    # ----------------------------------------------------------
    def setup_scene(self):
        """Setup scene dasar: sky color, fog, dll"""
        
        # Set background color (gradient langit)
        base.setBackgroundColor(0.35, 0.55, 0.85, 1.0)
        
        # Disable default fog
        self.render.set_fog(None)
        
        # Enable anti-aliasing (jika GPU support)
        try:
            from panda3d.core import AntialiasType
            self.render.set_antialias(AntialiasType.M_sample_4)
        except Exception:
            pass
        
        print("   🌅 Scene setup complete")
    
    # ----------------------------------------------------------
    # 3. SETUP LIGHTING (Pencahayaan)
    # ----------------------------------------------------------
    def setup_lighting(self):
        """Setup berbagai jenis lighting"""
        
        # --- Ambient Light (cahaya merata dari segala arah) ---
        ambient_light = AmbientLight("ambient-light")
        ambient_light.setColor(Vec4(0.3, 0.3, 0.4, 1.0))  # Biru keabu-abuan
        ambient_np = self.render.attach_new_node(ambient_light)
        self.render.set_light(ambient_np)
        
        # --- Directional Light (cahaya dari satu arah, seperti matahari) ---
        dir_light = DirectionalLight("directional-light")
        dir_light.setColor(Vec4(1.0, 0.95, 0.8, 1.0))  # Kuning hangat
        dir_light.set_specular_color(Vec4(0.5, 0.5, 0.5, 1.0))
        
        dir_np = self.render.attach_new_node(dir_light)
        dir_np.set_hpr(-45, -30, 0)  # Arah dari kanan atas
        self.render.set_light(dir_np)
        
        # --- Point Light (cahaya dari satu titik, seperti lampu) ---
        point_light = PointLight("point-light")
        point_light.setColor(Vec4(0.8, 0.6, 1.0, 1.0))  # Ungu kebiruan
        point_np = self.render.attach_new_node(point_light)
        point_np.set_pos(5, 5, 3)
        self.render.set_light(point_np)
        
        print("   💡 Lighting setup: Ambient + Directional + Point")
    
    # ----------------------------------------------------------
    # 4. BUAT OBJEK 3D (Primitive Shapes)
    # ----------------------------------------------------------
    def create_objects(self):
        """Buat berbagai objek 3D di scene"""
        
        # --- Ground Plane (Lantai) ---
        ground = self.loader.load_model("models:plane")
        ground.reparent_to(self.render)
        ground.set_scale(20, 20, 1)
        ground.set_pos(0, 0, -2)
        ground.set_color(0.3, 0.5, 0.3, 1.0)  # Hijau (rumput)
        
        # --- Box (Kubus Merah) ---
        box = self.loader.load_model("models:box")
        box.reparent_to(self.render)
        box.set_pos(-4, 2, -0.5)
        box.set_scale(1.5, 1.5, 1.5)
        box.set_color(0.9, 0.3, 0.3, 1.0)  # Merah
        
        # Simpan referensi untuk animasi
        self.box = box
        
        # --- Sphere (Bola Biru) ---
        sphere = self.loader.load_model("models:sphere")
        sphere.reparent_to(self.render)
        sphere.set_pos(3, -2, -0.5)
        sphere.set_scale(1.2, 1.2, 1.2)
        sphere.set_color(0.3, 0.5, 0.9, 1.0)  # Biru
        
        self.sphere = sphere
        
        # --- Cylinder (Silinder Kuning) ---
        cylinder = self.loader.load_model("models:cylinder")
        cylinder.reparent_to(self.render)
        cylinder.set_pos(0, -5, -1)
        cylinder.set_scale(0.8, 2, 0.8)
        cylinder.set_color(0.9, 0.8, 0.2, 1.0)  # Kuning
        
        self.cylinder = cylinder
        
        # --- Cone (Kerucung Hijau) ---
        cone = self.loader.load_model("models:cone")
        cone.reparent_to(self.render)
        cone.set_pos(-3, -4, -1.5)
        cone.set_scale(0.6, 2, 0.6)
        cone.set_color(0.3, 0.8, 0.4, 1.0)  # Hijau
        
        self.cone = cone
        
        # --- Torus (Cincin Ungu) ---
        torus = self.loader.load_model("models:torus")
        torus.reparent_to(self.render)
        torus.set_pos(5, 3, -0.5)
        torus.set_scale(1, 1, 1)
        torus.set_color(0.7, 0.3, 0.9, 1.0)  # Ungu
        
        self.torus = torus
        
        # --- Grid Helper (opsional, untuk visualisasi ruang) ---
        self._create_grid()
        
        print("   📦 Objects created: Box, Sphere, Cylinder, Cone, Torus")
    
    def _create_grid(self):
        """Buat grid di lantai sebagai referensi spasial"""
        from panda3d.core import LineSegs, Vec4
        
        grid = LineSegs()
        grid.set_color(Vec4(0.5, 0.5, 0.6, 0.3))
        
        # Garis horizontal dan vertikal
        for i in range(-10, 11):
            grid.begin_line()
            grid.draw_to(i * 2, -10 * 2, -1.9)
            grid.draw_to(i * 2, 10 * 2, -1.9)
            grid.close_line()
            
            grid.begin_line()
            grid.draw_to(-10 * 2, i * 2, -1.9)
            grid.draw_to(10 * 2, i * 2, -1.9)
            grid.close_line()
        
        grid_np = grid.create(True)
        grid_np.reparent_to(self.render)
    
    # ----------------------------------------------------------
    # 5. SETUP CAMERA CONTROL (Orbit dengan Mouse)
    # ----------------------------------------------------------
    def setup_camera_control(self):
        """Setup kontrol camera default (orbit, zoom, pan)"""
        
        # Set posisi awal camera
        self.base.camera.set_pos(8, -10, 5)
        self.base.camera.look_at(0, 0, 0)
        
        # Enable mouse control untuk orbit camera
        self.init_mouse_window()
        
        print("   📷 Camera: Orbit (Left Click + Drag), Zoom (Scroll)")
    
    # ----------------------------------------------------------
    # 6. SETUP UI (User Interface — HUD Text)
    # ----------------------------------------------------------
    def setup_ui(self):
        """Setup text overlay di layar"""
        
        # Title text di atas layar
        title_text = TextNode("title-text")
        title_text.set_text("🎮 Panda3D 3D Demo")
        title_text.set_align(TextNode.ACenter)
        title_text.set_font_size(0.04)
        
        title_np = aspect_2d.attach_new_node(title_text)
        title_np.set_pos(0, 0, 0.92)
        
        # Info text di bawah layar
        info_text = TextNode("info-text")
        info_text.set_text(
            "Left Click + Drag: Orbit | Scroll: Zoom | ESC: Quit"
        )
        info_text.set_align(TextNode.ACenter)
        info_text.set_font_size(0.025)
        
        info_np = aspect_2d.attach_new_node(info_text)
        info_np.set_pos(0, 0, -0.92)
    
    # ----------------------------------------------------------
    # 7. ANIMATION LOOP (Update Setiap Frame)
    # ----------------------------------------------------------
    def start_animation(self):
        """Mulai animasi loop"""
        
        # Task yang dipanggil setiap frame
        self.task_mgr.add(self.animate, "animate-task")
        
        print("   🔄 Animation loop started\n")
    
    def animate(self, task):
        """Update animasi setiap frame"""
        dt = global_clock.get_dt()  # Delta time (detik)
        t = global_clock.get_frame_time()  # Total waktu berjalan
        
        # Rotasi objek-objek
        if self.box:
            self.box.set_h(
                self.box, t * 30  # Rotasi horizontal
            )
        
        if self.sphere:
            self.sphere.set_r(
                self.sphere, t * 45  # Rotasi vertikal (roll)
            )
            # Bounce effect (naik-turun)
            bounce_y = math.sin(t * 2) * 0.5
            self.sphere.set_z(-0.5 + bounce_y)
        
        if self.cylinder:
            self.cylinder.set_h(
                self.cylinder, t * 20
            )
        
        if self.cone:
            # Cone: rotasi + scale pulse
            self.cone.set_r(self.cone, t * 60)
            pulse = 1.0 + math.sin(t * 3) * 0.15
            self.cone.set_scale(0.6 * pulse, 2, 0.6 * pulse)
        
        if self.torus:
            # Torus: orbit mengelilingi scene
            orbit_radius = 7
            orbit_x = math.cos(t * 0.5) * orbit_radius
            orbit_z = math.sin(t * 0.5) * orbit_radius
            self.torus.set_pos(orbit_x, -3, -0.5)
            self.torus.set_hpr(t * 50, t * 30, 0)
        
        return task.cont  # Lanjutkan task di frame berikutnya

# ============================================================
# 8. JALANKAN APLIKASI
# ============================================================
print("🎮 Panda3D 3D Demo dimulai!")
print("   Klik kiri + drag → Orbit camera")
print("   Scroll wheel     → Zoom in/out")
print("   ESC              → Keluar\n")

app = MyApp()
app.run()
