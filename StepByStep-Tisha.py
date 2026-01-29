# Prequsites
import pygame
import random
import sys
import math

# initialise the pygame library
pygame.init()

# Set up window
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Ashen Trials - Dev")


# Constants 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
HIGHLIGHT = (0, 102, 204)
font = pygame.font.Font(None, 50)
title_font = pygame.font.Font(None, 120)
STARTING_HEALTH = 100
ZONE_DAMAGE_PER_SECOND = 1
ZONE_START_RADIUS = 350
ZONE_MIN_RADIUS = 120
ZONE_SHRINK_RATE = 0.75
ZONE_RED_ALPHA = 115

ENEMY_SPAWN_RATE = 2.0  # Enemies spawn every 2 seconds
ENEMY_MAX_COUNT = 12   # Maximum number of enemies in the game at once
WAVE_DURATION = 25.0    # Each wave lasts for 25 seconds
ENEMY_DESPAWN_DISTANCE = 5000 # Distance from player at which enemies despawn

# Enemy type templates
ENEMY_TYPES = {
    "grunt": {"speed": 1.0, "hp": 30, "damage": 8, "cooldown": 0.9, "color": (200, 200, 200)},
    "runner": {"speed": 1.7, "hp": 20, "damage": 6, "cooldown": 0.7, "color": (255, 200, 120)},
    "tank": {"speed": 0.7, "hp": 60, "damage": 12, "cooldown": 1.2, "color": (170, 120, 255)},
}

# Loading and scaling the background image
bg_image = pygame.image.load("assets\Backdrops\game image menu backdrop.png")
bg_image = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

dark_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
dark_overlay.set_alpha(120)
dark_overlay.fill(BLACK)

# Drawing functions
def draw_text_centred(text, font, color, rect):
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center = rect.center)
    screen.blit(text_surface, text_rect)

def draw_title(text):
    title_surface = title_font.render(text, True, WHITE)
    title_shadow = title_font.render(text, True, BLACK)
    shadow_rect = title_shadow.get_rect(center = (SCREEN_WIDTH // 2 + 3, 123))
    title_rect = title_surface.get_rect(center = (SCREEN_WIDTH // 2, 120))
    screen.blit(title_shadow, shadow_rect)
    screen.blit(title_surface, title_rect)

# Menu System and UI navigation
BUTTON_WIDTH, BUTTON_HEIGHT = 300, 60
button_start_y = (SCREEN_HEIGHT - (5* BUTTON_HEIGHT + 4 *20)) // 2

class Menu:
    def __init__(self):
        self.state = "main" #---> Represents the current menu screen
        self.mouse_pos = (0, 0)

        self.buttons = { # ---> Defining all the buttons to be used in all of the menu screens
            "start": self.create_rect(0),
            "settings": self.create_rect(1),
            "creator": self.create_rect(2),
            "exit": self.create_rect(3),
            "back": self.create_rect(4),
            "volume": self.create_rect(0),
            "controls": self.create_rect(1)
        }

    def create_rect(self, index):
        x = (SCREEN_WIDTH - BUTTON_WIDTH) // 2
        y = button_start_y + index * (BUTTON_HEIGHT + 20)
        return pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
    
    def update_mouse(self, pos):
        self.mouse_pos = pos

    # Handling all of the button interactions:
    def handle_click(self):
        if self.state == "main":
            if self.buttons["start"].collidepoint(self.mouse_pos):
                self.state = "game"
                game.start_game()
            elif self.buttons["settings"].collidepoint(self.mouse_pos):
                self.state = "settings"
            elif self.buttons["creator"].collidepoint(self.mouse_pos):
                self.state = "creator"
            elif self.buttons["exit"].collidepoint(self.mouse_pos):
                pygame.quit()
                sys.exit()


        elif self.state == "settings":
            if self.buttons["volume"].collidepoint(self.mouse_pos):
                self.state = "volume"
            elif self.buttons["controls"].collidepoint(self.mouse_pos):
                self.state = "controls"
            elif self.buttons["back"].collidepoint(self.mouse_pos):
                self.state = "main"

        elif self.state in ["volume", "controls", "creator", "game"]:
            if self.buttons["back"].collidepoint(self.mouse_pos):
                if self.state in ["volume", "controls"]:
                    self.state = "settings"
                else:
                    self.state = "main"

# Drawing functions for each menu
    def draw(self):

        # Draw the background and overlay
        screen.blit(bg_image, (0, 0))
        screen.blit(dark_overlay, (0, 0))

        # Logic for which menu screen should be drawn
        if self.state == "main":
            self.draw_main_menu()
        elif self.state == "settings":
            self.draw_settings_menu()
        elif self.state == "volume":
            self.draw_volume_menu()
        elif self.state == "controls":
            self.draw_controls_menu()
        elif self.state == "creator":
            self.draw_creator_menu()
        elif self.state == "game":
            self.draw_game_menu()

    def draw_button(self, key, text=None):
        rect = self.buttons[key]
        hover = rect.collidepoint(self.mouse_pos)

        # Draw the button with a hover effect
        pygame.draw.rect(screen, HIGHLIGHT if hover else WHITE, rect, border_radius=10)

        # Draw the label on the button
        draw_text_centred(text if text else key.capitalize(), font, BLACK, rect)

    # Individual menu screen drawing methods

    def draw_main_menu(self):
        draw_title("Ashen Trials")
        for key in ["start", "settings", "creator", "exit"]:
            if key == "start":
                label = "Start Game" 
            else:
                label = key.capitalize()
            self.draw_button(key, label)

    def draw_settings_menu(self):
        draw_title("Settings")
        for key in ["volume", "controls"]:
            self.draw_button(key)
        self.draw_button("back", "Back")

    def draw_volume_menu(self):
        draw_title("Volume")
        draw_text_centred("Volume settings placeholder ... ", font, WHITE, pygame.Rect(0, 300, SCREEN_WIDTH, 60))
        self.draw_button("back", "Back")

    def draw_controls_menu(self):
            draw_title("Controls")
            draw_text_centred("Move: WASD", font, WHITE, pygame.Rect(0, 300, SCREEN_WIDTH, 60))
            draw_text_centred("Aim: Mouse", font, WHITE, pygame.Rect(0, 360, SCREEN_WIDTH, 60))
            draw_text_centred("Fire: Left Click", font, WHITE, pygame.Rect(0, 420, SCREEN_WIDTH, 60))
            self.draw_button("back", "Back")

    def draw_creator_menu(self):
            draw_title("Creator")
            draw_text_centred("Candidate name : Neelraj", font, WHITE, pygame.Rect(0, 240, SCREEN_WIDTH, 60))
            draw_text_centred("Candidate number : placeholder", font, WHITE, pygame.Rect(0, 300, SCREEN_WIDTH, 60))
            self.draw_button("back", "Back")

    def draw_game_menu(self):
            # Render the actual game screen when start game is pressed.
            game.draw()
 
class Game: # This is the main game class with all the actual round functionality
    def __init__(self):
        # Load map and player images
        self.map_image = pygame.image.load("assets\Backdrops\Castle Map zoomed out.png")
        self.map_width = self.map_image.get_width()
        self.map_height = self.map_image.get_height()

        self.game_active = False
        self.first_update = True

        self.zone_damage_timer = 0.0 # Timer to track zone damage intervals

        # Define the player image and zoom dimensions

        # Extracting the player image from the sprite sheet
        idle_sheet = pygame.image.load("assets\Medieval Warrior Pack 3\Sprites\Idle.png")

        frame_width = idle_sheet.get_width() // 10  # Because 10 frames in the idle sprite sheet
        frame_height = idle_sheet.get_height()

        self.player_image = idle_sheet.subsurface((0, 0, frame_width, frame_height))

        # Need to scale the actual player image to fit the zoom level
        scale = 3.1
        self.player_image = pygame.transform.scale(self.player_image,(int(frame_width * scale), int(frame_height * scale)))


        self.zoom = 4
        self.view_width = self.map_width // self.zoom
        self.view_height = self.map_height // self.zoom

        # Create collision mask for the map
        collision_image = pygame.image.load("assets\Backdrops\Castle Map zoomed out - obstacles editited.png")
        self.collision_mask = pygame.mask.from_threshold(collision_image, WHITE, (1,1,1))

        # Milesone 4 : Zone system variables
        self.last_tick = pygame.time.get_ticks()
        self.zone_radius = float(ZONE_START_RADIUS)
        self.zone_center = self.random_zone_center(ZONE_START_RADIUS)
        self.zone_min_radius = float(ZONE_MIN_RADIUS)
        self.zone_shrink_rate = float(ZONE_SHRINK_RATE)
        self.zone_damage_per_second = float(ZONE_DAMAGE_PER_SECOND)

        # milestone 5 : ENemy spawning system variables

        self.enemy_spawner = EnemySpawner(self)
        
        self.player = self.player_spawn()


    def start_game(self):
        self.game_active = True
        self.last_tick = pygame.time.get_ticks()
        self.zone_damage_timer = 0.0

    # Create the player spawning function and randomising spawn locations
    def player_spawn(self):
        while True:
            x = random.randint(50, self.map_width - 50)
            y = random.randint(50, self.map_height - 50)

            # Check for collision at the spawn point
            if self.collision_mask.get_at((x, y)):
                continue
            # Check zone distance
            zx, zy = self.zone_center
            dx = x - zx # Distance from zone center
            dy = y - zy

            distance = (dx * dx + dy * dy) ** 0.5
            if distance + 40 <= self.zone_radius: # Ensure player spawns inside safe zone
                return Player(x, y, self)
            
    def random_zone_center(self, radius):
        # Ensure radius fits inside map
        max_radius_x = self.map_width // 2
        max_radius_y = self.map_height // 2
        safe_radius = min(radius, max_radius_x, max_radius_y)

        x = random.randint(safe_radius, self.map_width - safe_radius)
        y = random.randint(safe_radius, self.map_height - safe_radius)

        return (x, y)

    def player_in_safe_zone(self):
        px, py = self.player.rect.center
        zx, zy = self.zone_center

        if py < (self.map_height / 2):
            buffer = self.zone_radius
            buffer += 50
        
        distance_from_zone = (((px - zx)**2 + ((py - zy))**2) ** 0.5)


        if distance_from_zone > self.zone_radius:
            return False
        else:
            return True

        # dx = px - zx
        # dy = py - zy    
        # distance = (dx * dx + dy * dy) ** 0.5
        # SAFE_BUFFER = 10  # Buffer to ensure player is fully inside the zone

        # return distance + self.player.radius <= (self.zone_radius - SAFE_BUFFER)

    def update_safe_zone(self, dt): # Update the safe zone radius
        if self.zone_radius > self.zone_min_radius: # Check if zone radius is above minimum
            self.zone_radius -= self.zone_shrink_rate * dt
            if self.zone_radius < self.zone_min_radius: # Clamp to min radius
                self.zone_radius = self.zone_min_radius

    def apply_zone_damage(self, dt):
        if self.player_in_safe_zone():
            self.zone_damage_timer = 0.0 # Reset timer if in safe zone
            return
        
        self.zone_damage_timer += dt

        if self.player_in_safe_zone() == False:
            self.player.take_damage_every_second(dt, self.zone_damage_per_second)
            
    def update(self):
        if not self.game_active: # If game is not active, skip update
            return

        now = pygame.time.get_ticks()
        dt = (now - self.last_tick) / 1000.0 # 
        self.last_tick = now

        self.player.update()

        if self.first_update:
            self.first_update = False
            return  # skip zone logic for first frame
        

        self.update_safe_zone(dt)
        self.apply_zone_damage(dt)
        self.enemy_spawner.update(dt)

    def draw(self):
        # Camera centred on the player
        cam_x = self.player.rect.centerx - self.view_width // 2
        cam_y = self.player.rect.centery - self.view_height // 2

        # Adjust the camera so that it doesnt go out of bounds
        cam_x = max(0, min(cam_x, self.map_width - self.view_width))
        cam_y = max(0, min(cam_y, self.map_height - self.view_height))

        # save a frame of the map as a subsurface for its current camera position
        sub_surface = self.map_image.subsurface((cam_x, cam_y, self.view_width, self.view_height))

        # Scale the subsarface frame so that it flls the entire screen
        zoomed_map = pygame.transform.scale(sub_surface, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(zoomed_map, (0, 0))

        player_screen_rect = self.player.image.get_rect(
            center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        )

        screen.blit(self.player.image, player_screen_rect)

        scale_x = SCREEN_WIDTH / self.view_width
        scale_y = SCREEN_HEIGHT / self.view_height

        # Convert zone world coords to screen coords
        zx, zy = self.zone_center
        zone_screen_x = int((zx - cam_x) * scale_x)
        zone_screen_y = int((zy - cam_y) * scale_y)
        zone_screen_r = int(self.zone_radius * scale_x)

        # --- DEBUG: Highlight actual damage area (outside safe zone) --- 
        debug_damage = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA) 
        # Fill entire screen with yellow (damage area) 
        debug_damage.fill((255, 255, 0, 90)) # yellow, semi-transparent 
        # Cut out the safe zone so it stays normal 
        pygame.draw.circle(debug_damage, (0, 0, 0, 0), (zone_screen_x, zone_screen_y), zone_screen_r ) # fully transparent hole 
        screen.blit(debug_damage, (0, 0)) # --- END DEBUG ---

        # Redoverlay across the screen
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((255, 0, 0, ZONE_RED_ALPHA))

        # Cut out the safe zone circle from the overlay
        pygame.draw.circle(overlay, (0, 0, 0, 0), (zone_screen_x, zone_screen_y), zone_screen_r)
        screen.blit(overlay, (0, 0))

        # Draw the zone boundary
        pygame.draw.circle(screen, WHITE, (zone_screen_x, zone_screen_y), zone_screen_r, 3)

        # Health UI
        ui_font = pygame.font.Font(None, 40)
        hp_text = ui_font.render(f"HP: {int(self.player.health)}", True, WHITE)
        screen.blit(hp_text, (20, 20))

        # ENemy
        self.enemy_spawner.draw(cam_x, cam_y, scale_x, scale_y)

class Player:
    def __init__(self, x, y, game):
        self.game = game
        self.health = STARTING_HEALTH

        # Extracting the player image from the sprite sheet
        idle_sheet = pygame.image.load("assets\Medieval Warrior Pack 3\Sprites\Idle.png")

        frame_width = idle_sheet.get_width() // 10  # Because 10 frames in the idle sprite sheet
        frame_height = idle_sheet.get_height()

        idle_frame = idle_sheet.subsurface((0, 0, frame_width, frame_height))

        # Need to scale the actual player image to fit the zoom level
        scale = 3.1
        self.idle_image = pygame.transform.scale(idle_frame,(int(frame_width * scale), int(frame_height * scale)))

        self.image = self.idle_image

        # Load the running animation sheet
        self.run_sheet  = pygame.image.load("assets\Medieval Warrior Pack 3\Sprites\Run.png")
        self.load_run_frames()

        # animation variables
        self.current_frame = 0
        self.animation_timer = 0
        self.frame_delay = 100
        self.facing_right = True
        self.moving = False
        self.damage_timer = 0.0

        # Movement variables
        self.rect = self.image.get_rect(center = (x, y))
        self.velocity = pygame.math.Vector2(0, 0)
        self.speed = 2.5

        self.radius = min(self.rect.width, self.rect.height) * 0.35


    def load_run_frames(self):
        frame_width = self.run_sheet.get_width() // 6       # Because there are 6 frames in the sheet
        frame_height = self.run_sheet.get_height()
        
        scale = 3

        self.run_right = [
            pygame.transform.scale(
                self.run_sheet.subsurface(pygame.Rect(i * frame_width, 0, frame_width, frame_height)),
                (int(frame_width * scale), int(frame_height * scale))
            )
            for i in range(6)
        ]

        # creating flipped versions for left movement
        self.run_left = [
            pygame.transform.flip(frame, True, False)
            for frame in self.run_right
        ]

        
    def handle_input(self):
        keys = pygame.key.get_pressed()
        direction = pygame.math.Vector2(keys[pygame.K_d] - keys[pygame.K_a], keys[pygame.K_s] - keys[pygame.K_w])
        
        if direction.length_squared() > 0:
            self.velocity = direction.normalize() * self.speed
        else:
            self.velocity = pygame.math.Vector2(0, 0)

    def update(self):
        self.handle_input()

        old_pos = self.rect.center
        self.rect.center += self.velocity

        # collision detection
        x = int(self.rect.centerx)
        y = int(self.rect.centery)

        # clamp edges
        x = max(0, min(x, self.game.map_width - 1))
        y = max(0, min(y, self.game.map_height - 1))

        # If colliding then revert to old position
        if self.game.collision_mask.get_at((x, y)):
            self.rect.center = old_pos

        # Animation switching
        self.moving =  self.velocity.length_squared() > 0

        if self.moving:
            self.facing_right = self.velocity.x >= 0
            self.animate()
        else:
            self.image = self.idle_image

    def animate(self):
        now = pygame.time.get_ticks()
        if now - self.animation_timer > self.frame_delay:
            self.animation_timer = now
            self.current_frame = (self.current_frame + 1) % len(self.run_right)

            if self.facing_right:
                self.image = self.run_right[self.current_frame]
            else:
                self.image = self.run_left[self.current_frame]

    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0

    def take_damage_every_second(self, dt, amount):
        self.damage_timer += dt
        if self.damage_timer >= 1.0:
            self.take_damage(amount)
            self.damage_timer = 0.0

class Enemy: # Basic enemy class template
    def __init__(self, x, y, game, enemy_type):
        self.game = game
        self.type = enemy_type
        stats = ENEMY_TYPES[self.type] # Get stats from the enemy type template
        self.speed = stats["speed"]
        self.health = stats["hp"]
        self.damage = stats["damage"]
        self.attack_cooldown = stats["cooldown"]
        self.color = stats["color"]
        # simple circle for enemy representation
        if self.type != "tank":
            self.radius = 18
        else:
            self.radius = 24
        self.pos = pygame.math.Vector2(x, y)
        self.velocity = pygame.math.Vector2(0, 0)
        # Attack timing
        self.time_since_attack = 0.0
        # Used to prevent glitching near obstacles
        self.last_pos = self.pos.copy()


    def is_alive(self):
        return self.health > 0
    
    def move_towrds_player(self, dt):
        px, py = self.game.player.rect.center
        direction = pygame.math.Vector2(px - self.pos.x, py - self.pos.y)

        if direction.length_squared() > 0:
            direction = direction.normalize()
            self.velocity = direction * self.speed

        self.pos += self.velocity

    def can_attack_player(self):
        px, py = self.game.player.rect.center
        distance = pygame.math.Vector2(px - self.pos.x, py - self.pos.y).length()
        touching = distance <= self.radius + self.game.player.radius
        cooldown_ready = self.time_since_attack >= self.attack_cooldown
        return touching and cooldown_ready

    def update(self, dt):
        self.time_since_attack += dt
        self.move_towrds_player(dt)

        if self.can_attack_player():
            self.game.player.take_damage(self.damage)
            self.time_since_attack = 0.0

    
    def update_enemies(self, dt):
        self.spawn_timer += dt

        if self.spawn_timer >= ENEMY_SPAWN_RATE and len(self.enemies) < ENEMY_MAX_COUNT:
            self.spawn_enemy()
            self.spawn_timer = 0.0

        for enemy in self.enemies:
            enemy.update(dt)

            if enemy.is_alive():
                self.enemies = [enemy]

        self.wave_timer += dt
        if self.wave_timer >= WAVE_DURATION:
            self.wave_timer = 0.0
            self.wave_number += 1

    def draw(self, cam_x, cam_y, scale_x, scale_y):
        screen_x = int((self.pos.x - cam_x) * scale_x)
        screen_y = int((self.pos.y - cam_y) * scale_y)

        pygame.draw.circle(screen, self.color, (screen_x, screen_y), int(self.radius))

class EnemySpawner:
    def __init__(self, game):
        self.game = game
        self.enemies = []
        self.spawn_timer = 0.0
        self.wave_timer = 0.0
        self.wave_number = 1

    def enemy_type_for_wave(self):
        if self.wave_number <= 2:
            return "grunt"
        elif self.wave_number <= 4:
            return random.choice(["grunt", "runner"])
        else:
            return random.choice(["grunt", "runner", "tank"])
        
    def get_spawn_position_near_player(self):
        px, py = self.game.player.rect.center
        
        for i in range (50):
            angle = random.uniform(0, 360)
            distance = random.randint(300, 600)

            x = int(px + distance * math.cos(math.radians(angle)))
            y = int(py + distance * math.sin(math.radians(angle)))

            if 0 <= x < self.game.map_width and 0 <= y < self.game.map_height:
                if not self.game.collision_mask.get_at((x, y)):
                    zx, zy = self.game.zone_center
                    if ((x - zx) ** 2 + (y - zy) ** 2) ** 0.5 <= self.game.zone_radius:
                        return (x, y)
        return None
    
    def spawn_enemy(self):
        if len(self.enemies) >= ENEMY_MAX_COUNT:
            return
        
        pos = self.get_spawn_position_near_player()
        if pos is None:
            return
        
        enemy_type = self.enemy_type_for_wave()
        enemy = Enemy(pos[0], pos[1], self.game, enemy_type)
        self.enemies.append(enemy)

    def update(self, dt):
        self.spawn_timer += dt
        self.wave_timer += dt

        if self.spawn_timer >= ENEMY_SPAWN_RATE:
            self.spawn_enemy()
            self.spawn_timer = 0.0

        if self.wave_timer >= WAVE_DURATION:
            self.wave_timer = 0.0
            self.wave_number += 1

        for enemy in self.enemies:
            enemy.update(dt)
            if not enemy.is_alive():
                self.enemies.remove(enemy)

    def draw(self, cam_x, cam_y, scale_x, scale_y):
        for enemy in self.enemies:
            enemy.draw(cam_x, cam_y, scale_x, scale_y)


# Main game loop entrypoint
if __name__ == "__main__":
    menu = Menu()
    game = Game()
    running = True

    while running:
        menu.update_mouse(pygame.mouse.get_pos())

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                menu.handle_click()

        # Update and draw based on the current game state
        if menu.state == "game":
            game.update()
            game.draw()
        else:
            menu.draw()

        # update the display
        pygame.display.flip()
        
    # exit the window
    pygame.quit()
    sys.exit()    

#     Traceback (most recent call last):
#   File "c:/Users/19-NPot/OneDrive - Southend High School for Girls/Education/CS/Coursework/Game dev/StepByStep-Tisha.py", line 663, in <module>
#     game.draw()
#   File "c:/Users/19-NPot/OneDrive - Southend High School for Girls/Education/CS/Coursework/Game dev/StepByStep-Tisha.py", line 388, in draw
#     self.enemy_spawner.draw(cam_x, cam_y, scale_x, scale_y)
#   File "c:/Users/19-NPot/OneDrive - Southend High School for Girls/Education/CS/Coursework/Game dev/StepByStep-Tisha.py", line 642, in draw
#     enemy.draw(cam_x, cam_y, scale_x, scale_y)
# AttributeError: 'Enemy' object has no attribute 'draw'
