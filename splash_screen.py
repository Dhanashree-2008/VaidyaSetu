# splash_screen.py
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import first_interface
import math
import random

class SplashScreen:
    def __init__(self):
        # Main window
        self.window = tk.Tk()
        self.window.overrideredirect(True)
        self.window.geometry("1440x900")
        self.window.configure(bg="#0d1b2a")
        self.center_window()
        
        # Canvas for particles and animations
        self.canvas = tk.Canvas(self.window, bg="#0d1b2a", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
        # Particles system
        self.particles = []
        self.create_particles(50)
        
        # Interactive elements
        self.create_interactive_elements()
        
        # Start animations
        self.animate_particles()
        self.animate_logo_reveal()
        
        # Bind interactions
        self.bind_interactions()
        
        self.window.mainloop()
    
    def center_window(self):
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")
    
    def create_particles(self, count):
        colors = ["#227C9D", "#17C3B2", "#FFCB77", "#FE6D73"]
        for _ in range(count):
            x = random.randint(0, 1440)
            y = random.randint(0, 900)
            size = random.randint(2, 6)
            color = random.choice(colors)
            speed = random.uniform(0.5, 2)
            angle = random.uniform(0, 2 * math.pi)
            
            particle = {
                'id': self.canvas.create_oval(x, y, x+size, y+size, fill=color, outline=""),
                'x': x, 'y': y, 'size': size, 'color': color, 
                'speed': speed, 'angle': angle, 'pulse': 0
            }
            self.particles.append(particle)
    
    def create_interactive_elements(self):
        # Logo container with gradient background
        self.logo_container = self.canvas.create_rectangle(570, 200, 870, 500, fill="#1b3a4b", outline="#227C9D", width=2)
        
        # Load and display logo
        logo_img = Image.open("./Images/FINAL_LOGO.png").resize((250, 250))
        self.logo_photo = ImageTk.PhotoImage(logo_img)
        self.logo_item = self.canvas.create_image(720, 350, image=self.logo_photo, state='hidden')
        
        # Quote text
        self.quote_text = self.canvas.create_text(720, 550, text="", fill="white", 
                                                 font=("Arial", 20, "bold"), state='hidden')
        
        # Circular progress indicator
        self.progress_circle = self.canvas.create_arc(670, 600, 770, 700, start=0, extent=0,
                                                     outline="#17C3B2", width=4, style='arc')
        
        # Progress percentage
        self.progress_text = self.canvas.create_text(720, 650, text="0%", fill="white",
                                                   font=("Arial", 14), state='hidden')
        
        # Interactive skip button with hover effects
        self.skip_button = self.canvas.create_rectangle(650, 720, 790, 760, fill="#227C9D", 
                                                       outline="#17C3B2", width=2, tags="skip")
        self.skip_text = self.canvas.create_text(720, 740, text="Tap to Continue", fill="white",
                                               font=("Arial", 12, "bold"), tags="skip")
    
    def animate_particles(self):
        for particle in self.particles:
            # Move particle
            particle['x'] += math.cos(particle['angle']) * particle['speed']
            particle['y'] += math.sin(particle['angle']) * particle['speed']
            
            # Bounce off edges
            if particle['x'] <= 0 or particle['x'] >= 1440:
                particle['angle'] = math.pi - particle['angle']
            if particle['y'] <= 0 or particle['y'] >= 900:
                particle['angle'] = -particle['angle']
            
            # Pulsing effect
            particle['pulse'] = (particle['pulse'] + 0.1) % (2 * math.pi)
            pulse_size = particle['size'] + math.sin(particle['pulse']) * 1
            
            # Update particle position and size
            self.canvas.coords(particle['id'],
                             particle['x'], particle['y'],
                             particle['x'] + pulse_size, particle['y'] + pulse_size)
            
            # Occasionally change direction
            if random.random() < 0.02:
                particle['angle'] += random.uniform(-0.5, 0.5)
        
        self.window.after(30, self.animate_particles)
    
    def animate_logo_reveal(self):
        # Animate logo container
        self.animate_container_grow()
        
        # Reveal logo with fade-in
        self.window.after(1000, self.fade_in_logo)
        
        # Animate quote text
        self.window.after(1500, self.type_quote)
    
    def animate_container_grow(self):
        # Start with small container and grow to full size
        initial_size = 50
        center_x, center_y = 720, 350
        
        def grow_step(current_size):
            if current_size < 150:  # Half of 300 (container width/height)
                new_size = current_size + 5
                self.canvas.coords(self.logo_container,
                                 center_x - new_size, center_y - new_size,
                                 center_x + new_size, center_y + new_size)
                self.window.after(16, lambda: grow_step(new_size))
            else:
                # Set final coordinates
                self.canvas.coords(self.logo_container, 570, 200, 870, 500)
        
        grow_step(initial_size)
    
    def fade_in_logo(self):
        self.canvas.itemconfig(self.logo_item, state='normal')
        
        # Add glowing effect
        self.create_glow_effect()
    
    def create_glow_effect(self):
        # Create multiple concentric circles for glow effect
        glow_circles = []
        for i in range(5):
            radius = 130 + i * 10
            alpha = 0.3 - i * 0.05
            color = f"#17C3B2"
            circle = self.canvas.create_oval(720-radius, 350-radius, 720+radius, 350+radius,
                                           outline=color, width=2, state='hidden')
            glow_circles.append(circle)
        
        # Animate glow
        self.animate_glow(glow_circles, 0)
    
    def animate_glow(self, circles, phase):
        for i, circle in enumerate(circles):
            self.canvas.itemconfig(circle, state='normal')
            scale = 1 + 0.1 * math.sin(phase + i * 0.5)
            radius = (130 + i * 10) * scale
            self.canvas.coords(circle, 
                            720-radius, 350-radius, 720+radius, 350+radius)
        
        self.window.after(50, lambda: self.animate_glow(circles, phase + 0.1))
    
    def type_quote(self):
        full_text = "Connecting Healthcare Digitally"
        self.type_text_animation(full_text, 0)
    
    def type_text_animation(self, text, index):
        if index <= len(text):
            current_text = text[:index]
            self.canvas.itemconfig(self.quote_text, text=current_text, state='normal')
            
            # Add cursor effect
            cursor = "|" if index % 2 == 0 else ""
            self.canvas.itemconfig(self.quote_text, text=current_text + cursor)
            
            self.window.after(100, lambda: self.type_text_animation(text, index + 1))
        else:
            # Start progress animation after text is complete
            self.canvas.itemconfig(self.progress_text, state='normal')
            self.start_progress_animation()
    
    def start_progress_animation(self):
        self.progress_value = 0
        self.animate_progress_circle()
    
    def animate_progress_circle(self):
        if self.progress_value < 100:
            self.progress_value += 1
            
            # Update circle
            extent = 3.6 * self.progress_value
            self.canvas.itemconfig(self.progress_circle, extent=extent)
            
            # Update text
            self.canvas.itemconfig(self.progress_text, text=f"{self.progress_value}%")
            
            # Vary speed for more natural feel
            delay = max(20, 40 - self.progress_value * 0.3)
            self.window.after(int(delay), self.animate_progress_circle)
        else:
            # Progress complete, enable skip button
            self.canvas.itemconfig(self.progress_text, text="Ready!")
    
    def bind_interactions(self):
        # Bind click events to skip button
        self.canvas.tag_bind("skip", "<Button-1>", self.on_skip_click)
        self.canvas.tag_bind("skip", "<Enter>", self.on_skip_hover)
        self.canvas.tag_bind("skip", "<Leave>", self.on_skip_leave)
        
        # Bind click anywhere to skip
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        
        # Bind keyboard
        self.window.bind("<Key>", self.on_key_press)
    
    def on_skip_hover(self, event):
        self.canvas.itemconfig(self.skip_button, fill="#17C3B2")
        self.canvas.itemconfig(self.skip_text, text="Click to Start →")
    
    def on_skip_leave(self, event):
        self.canvas.itemconfig(self.skip_button, fill="#227C9D")
        self.canvas.itemconfig(self.skip_text, text="Tap to Continue")
    
    def on_skip_click(self, event):
        self.launch_main()
    
    def on_canvas_click(self, event):
        # Check if click is not on skip button
        items = self.canvas.find_withtag("current")
        if not any("skip" in self.canvas.gettags(item) for item in items):
            self.launch_main()
    
    def on_key_press(self, event):
        if event.keysym in ["Return", "Escape", "space"]:
            self.launch_main()
    
    def launch_main(self):
        # Create fade out effect
        self.fade_out_animation(1.0)
    
    def fade_out_animation(self, alpha):
        if alpha > 0:
            # Set window transparency
            self.window.attributes('-alpha', alpha)
            self.window.after(20, lambda: self.fade_out_animation(alpha - 0.05))
        else:
            self.window.destroy()
            app = first_interface.HospitalRoot()
            app.show_root_interface()


if __name__ == "__main__":
    SplashScreen()