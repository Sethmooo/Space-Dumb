import pygame

from pygame.image import load

import random


pygame.init()

pygame.font.init()
my_font = pygame.font.SysFont('Comic Sans MS', 50)
game_over = pygame.font.SysFont('Comic Sans MS', 30)
 
screen_width = 800 # Global variables 
screen_height = 600
last_frame = 0
current_frame = 0
rock_cooldown = 1000
player_death = pygame.USEREVENT + 1
player_alive = pygame.USEREVENT + 2

score = 0



screen = pygame.display.set_mode((screen_width, screen_height))
surface_text = my_font.render(str(score), False, (50,200,50))
play_again = game_over.render("Hey you suck!! GET A LIFE! Press x LOSER!!!", False, (200,50,50))
pygame.display.set_caption("Space Dump!")
 



def redrawGameWindow():  # Need to update the screen every frame or game won't work
       screen.fill((50,50,100))
       ship.draw(screen)
       surface_text = my_font.render(str(score), False, (50,200,50))
       screen.blit(surface_text, (5 ,0))
       for beam in beams:
           beam.draw(screen)
       for ast in astroids:
          ast.draw(screen)
       
          

       pygame.display.update() 




class projectile(object): # Object is a building while the class is the blueprint for like the 3rd floor of building.
   def __init__(self,x,y,horiz,vert): # In this init allows you to customize and change the class.  
      self.x = x
      self.y = y
      self.horiz = horiz
      self.vert = vert
      self.laser_sprite = pygame.image.load('Ship_laser.png').convert_alpha()
      self.laser_sprite = pygame.transform.scale(self.laser_sprite,
                                                   (self.laser_sprite.get_width() * 4,
                                                   self.laser_sprite.get_height()* 4) )
      self.height = self.laser_sprite.get_height()
      self.width = self.laser_sprite.get_width() 
      self.hitbox_w = self.width 
      self.hitbox_h = self.height 
      self.hitbox_s = pygame.Surface((self.width,self.height)) # the projectile hit box. Use the same idea for all other objects in the game  
      self.hitbox_s.set_alpha(0)
      self.hitbox_s.fill((169,69,69))
   
      self.vel = 5
      
      
   def draw(self,screen):
      if self.x < 0 or self.x > screen_width or self.y < 0 or self.y > screen_height:
         beams.remove(self)
         del self
         return # Return would return to the redraw function   
      self.x += self.vel * self.horiz  # how we are moving this is the same idea for all the classes as well. 
      self.y += self.vel * self.vert
      screen.blit(self.hitbox_s , (self.x  - (self.width) / 2, self.y - (self.height) / 2)) # Math to center the hitbox to our sprite
      screen.blit(self.laser_sprite, (self.x - self.width / 2 ,self.y - self.height / 2 )) # the sprite 
      
   
        

class player(object):

   def __init__(self,x,y,width,height): # These are the paramenters that are being set for this class meaning the object will follow this blueprint
      self.x = x
      self.y = y
      self.horiz = 0
      self.vert = 0
      self.direction = [1,0]
      self.vel = 5
      self.cooldown = 200
      self.player_sprite = pygame.image.load('Ship.png').convert_alpha()
      self.player_sprite = pygame.transform.scale(self.player_sprite,
                                 (self.player_sprite.get_width() * 4,
                                  self.player_sprite.get_height() * 4))
      self.width = self.player_sprite.get_width() 
      self.height = self.player_sprite.get_height()
      self.hitbox_w = width 
      self.hitbox_h = height 
      self.hitbox_s = pygame.Surface((width,height)) # the player hit box
      self.hitbox_s.set_alpha(0) # Control seeing the hitbox (Same for all classes)
      self.hitbox_s.fill((169,69,69))
   
   def kill(self):
      del self.player_sprite
      pygame.event.post(pygame.event.Event(player_death))
      del self

      

      
      
      
   
   def draw(self,screen): # Method that will draw anytime it's called 
      self.x += self.vel * self.horiz
      self.y += self.vel * self.vert
      #pygame.draw.rect(screen, (169,69,69),(self.x + (self.player_sprite.get_width()- self.hitbox_w)/ 2, self.y + (self.player_sprite.get_height() - self.hitbox_h) / 2, self.hitbox_w, self.hitbox_h))
      screen.blit(self.hitbox_s , (self.x + (self.player_sprite.get_width()- self.hitbox_w)/ 2, self.y + (self.player_sprite.get_height() - self.hitbox_h) / 2))
      screen.blit(self.player_sprite, (self.x,self.y))

   

      

class space_rock(object):
   
   def __init__(self,speed):
      self.x = random.randrange(400, 799)
      self.y = random.randrange(300, 599)
      self.direction_x = random.choice([-1, 1])
      self.direction_y = random.choice([-1, 1])
      self.astroid_sprite = pygame.image.load('Astroid_1.png').convert_alpha() # surface you are loading
      self.astroid_sprite = pygame.transform.scale(self.astroid_sprite,
                                                   (self.astroid_sprite.get_width() * 4,
                                                   self.astroid_sprite.get_height()* 4))
      self.speed = speed
      self.width = self.astroid_sprite.get_width() 
      self.height = self.astroid_sprite.get_height()
      self.hitbox_w = self.width 
      self.hitbox_h = self.height
      self.hitbox_a = pygame.Surface((self.width, self.height))
      self.hitbox_a.set_alpha(0)
      self.hitbox_a.fill((169,69,69))

      

   def draw(self,screen):
      if self.x < 0 or self.x > screen_width or self.y < 0 or self.y > screen_height:
         astroids.remove(self)
         del self
         return
      self.x += self.speed * self.direction_x 
      self.y += self.speed * self.direction_y
      screen.blit(self.astroid_sprite, (self.x, self.y)) 
      screen.blit(self.hitbox_a , (self.x + (self.astroid_sprite.get_width() - self.hitbox_w)/ 2, self.y + (self.astroid_sprite.get_height() - self.hitbox_h) / 2))  

   
    
ship = player(100, 410,130,80) # Ship in this case is going to refer to the player class. So in this case ship is self. THIS IS THE OBJECT!


astroids = []

def boundries():
   if ship.x < 0: # just the players x same for y
      ship.x = 0
   if ship.x + ship.width >= screen_width: # did this in accordance to the player sprite 
      ship.x = screen_width - ship.width
   if ship.y <= 0: 
      ship.y = 0
   if ship.y + ship.height >= screen_height: 
      ship.y = screen_height - ship.height

def collision():
   for ast in astroids:
      for beam in beams:
         if (beam.x < ast.x + ast.width and 
           beam.x + beam.hitbox_w > ast.x and 
           beam.y < ast.y + ast.height and 
           beam.y + beam.hitbox_h > ast.y):
            global score             # This is referring to the score up top. Need it so pthon nows what score is in this context. 
            astroids.remove(ast)  # you have to remove the astroid from the list 
            del ast # then delete it 
            score += 1 # then add the score 
            return # if you don't return the value the loop will keep on checking the list for the iterration in this context we will return where the function is called  
      if ((ship.x < ast.x + ast.width and  
           ship.x + ship.hitbox_w > ast.x and 
           ship.y < ast.y + ast.height and 
           ship.y + ship.hitbox_h > ast.y)):
            ship.kill()
            pygame.event.post(pygame.event.Event(player_death)) # in the event the player does get hit by the astroid. 
            pygame.event.clear(player_alive)
      
         
            
       
run = True
beams = [] # The list itself doesn't have property to change. But we will adding the beams to this lis using the proj class as a template 

pygame.event.post(pygame.event.Event(player_alive))

while run:   
    for event in pygame.event.get():
        if event.type == player_alive: # the player is alive then we run the main game loop 
               pygame.event.post(pygame.event.Event(player_alive))
               current_frame = pygame.time.get_ticks()

               delta = current_frame - last_frame   # In science world delta means change in something. (Think of it like climate change isn't that a fun topic hahahahaha)

               
               
               pygame.time.delay(1000 // 60) # If don't have this then you won't have a frame rate, you can have some whacky interactions and you'll smell. 1000 // 60 that will give us 60 fps (or more like 62-63 fps)

                  
               ship.horiz = 0 # == is a comparison and = is assigning a value!
               ship.vert = 0
                  
               keys = pygame.key.get_pressed()  # This is and below will be how the player controls the ship
               
               # works like a grid that you would see in Math 
               if keys[pygame.K_LEFT]:
                  ship.horiz = -1     # -1 is to the left 
                  ship.direction[0] = ship.horiz
                  ship.direction[1] = ship.vert
               if keys[pygame.K_RIGHT]:
                  ship.horiz = 1     # 1 is to the right
                  ship.direction[0] = ship.horiz
                  ship.direction[1] = ship.vert
               if keys[pygame.K_UP]:
                  ship.vert = -1     # -1 is to the top 
                  ship.direction[1] = ship.vert #
                  ship.direction[0] = ship.horiz
               if keys[pygame.K_DOWN]:
                  ship.vert = 1     # 1 is to the bottom 
                  ship.direction[1] = ship.vert
                  ship.direction[0] = ship.horiz
               if keys[pygame.K_SPACE]:
                  if len(beams) < 1000 and ship.cooldown >= 200: # control the amount of beams player has and a timer for when they can shoot 
                     ship.cooldown = 0
                     beams.append(projectile(       # What this is doing is using the projectile class as a blueprint. What you are adding here will go to the list beams
                        round(ship.x+ship.width//2),
                        round(ship.y + ship.height//2), # Each beam will be the same shape but will shoot depending on where the player is. (In this case ship!) 
                        ship.direction[0],
                        ship.direction[1],
                        )
                     )
               if ship.cooldown <= 200: 
                     ship.cooldown += delta
                     
               if rock_cooldown <= 1000:   # timer for astroids as the rock_cooldown is less then 1000
                  rock_cooldown += delta   # then keep adding to delta aka how we are keeping time

               if len(astroids) < 1000 and rock_cooldown >= 1000: 
                     rock_cooldown = 0
                     astroids.append(space_rock(1))
               
               
               
               boundries() # will read the logic we have for the screen/player up above
               
               redrawGameWindow() # updates the screen, player, score and astroid. 

               collision() # Will read the collision logic that we set up above. Also this is where return is returning to in our function! 

               last_frame = current_frame
           
        if event.type == pygame.QUIT:
          run = False             # This would be how you stop the loop therefore you stop the game. So if the player closes window.  

        if event.type == player_death: # If the player dies then we run the game over screen.
           keys = pygame.key.get_pressed()
           screen.fill((50,50,100))
           pygame.event.post(pygame.event.Event(player_death)) # will post the game over font in the event the player dies 
           screen.blit(play_again, (90, 260)) # game over 
           pygame.display.update()
           if keys[pygame.K_x]: # Press x to close game
                  run = False
         
pygame.quit()