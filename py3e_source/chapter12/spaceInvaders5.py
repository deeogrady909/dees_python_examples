import math, random, time
from livewires import games, color

games.init(screen_width = 640, screen_height = 480, fps = 50)


class Alien(games.Sprite):
    """
    The Alien moves right and left and down
    """
    image = games.load_image("alien8.png")

    total = 0

    def __init__(self, game, x = 55, y = 55, speed = 2, odds_change = 200):
        """ Initialize the Chef object. """
        super(Alien, self).__init__(image = Alien.image,
                                   x = x,
                                   y = y,
                                   dx = speed)
        Alien.total += 1

        self.game = game
        

    def update(self):
        """ Determine if direction needs to be reversed. """
        if self.left < 0 or self.right > games.screen.width:
            self.dx = -self.dx
            self.y  = self.y + 100

        if self.overlapping_sprites:
            for sprite in self.overlapping_sprites:
                sprite.die()
            self.die()
            

    def die(self):
        """ Destroy self and leave explosion behind. """
        Alien.total -= 1
        
        new_explosion = Explosion(x = self.x, y = self.y)
        games.screen.add(new_explosion)

        if Alien.total == 0 and self.game.level != 3:
            self.game.next_level()
        elif Alien.total == 0 and self.game.level == 3:
            if self.game.winner != "Alien":
                self.game.set_winner("Player")
        
        self.destroy()
        


class Explosion(games.Animation):
    """ Explosion animation. """
    sound = games.load_sound("explosion.wav")
    images = ["explosion1.bmp",
              "explosion2.bmp",
              "explosion3.bmp",
              "explosion4.bmp",
              "explosion5.bmp",
              "explosion6.bmp",
              "explosion7.bmp",
              "explosion8.bmp",
              "explosion9.bmp"]

    def __init__(self, x, y):
        super(Explosion, self).__init__(images = Explosion.images,
                                        x = x, y = y,
                                        repeat_interval = 4, n_repeats = 1,
                                        is_collideable = False)
        Explosion.sound.play()


                    
class Ship(games.Sprite):
    """
    A space ship
    """
    image = games.load_image("ship.bmp")

    MISSILE_DELAY = 25

    def __init__(self, game):
        """ Initialize Pan object and create Text object for score. """
        super(Ship, self).__init__(image = Ship.image,
                                  x = games.mouse.x,
                                  bottom = games.screen.height)
        self.game = game
        
        self.missile_wait = 0
       

    def update(self):

        if games.keyboard.is_pressed(games.K_LEFT):
            self.x -= 2
        if games.keyboard.is_pressed(games.K_RIGHT):
            self.x += 2

        if self.missile_wait > 0:
            self.missile_wait -= 1

        # fire missile if spacebar pressed and missile wait is over   
        if games.keyboard.is_pressed(games.K_SPACE) and self.missile_wait == 0:
            new_missile = Missile(self, self.x, self.y)
            games.screen.add(new_missile)
            self.missile_wait = Ship.MISSILE_DELAY


    def die(self):
        """ Destroy self and leave explosion behind. """
        new_explosion = Explosion(x = self.x, y = self.y)
        games.screen.add(new_explosion)

        # add message - game over, you lose!
        self.game.set_winner("Alien")
        self.destroy()
        

class Missile(games.Sprite):

    """ A missile launched by the player's ship. """
    image = games.load_image("missile.bmp")
    sound = games.load_sound("missile.wav")
    BUFFER = 40
    

    def __init__(self, ship, ship_x, ship_y):

        super(Missile, self).__init__(image = Missile.image)        

        """ Initialize missile sprite. """
        Missile.sound.play()

        self.ship = ship      
        self.x = ship_x
        self.y = ship_y
        
        
    def update(self):
        """ Move the missile. """
        self.dy = -10

    def die(self):
        """ Destroy self. """
        self.ship.game.update_score()
        self.destroy()

class Game(object):
    
    def __init__(self):
        """ Initialize Game object. """
        # set level
        self.level = 1
        self.winner = ""

        # load sound for level advance
        self.sound = games.load_sound("level.wav")

        """ Play the game. """
        wall_image = games.load_image("nebula.jpg", transparent = False)
        games.screen.background = wall_image

        # create the score text box
        self.score = games.Text(value = 0, size = 25, color = color.black,
                                top = 5, right = games.screen.width - 10)
        games.screen.add(self.score)

        # create the level text box
        self.level_display = games.Text(value = 1, size = 25, color = color.black,
                                top = 5, right = 55, left = 15)
        games.screen.add(self.level_display)

        the_ship = Ship(self)
        games.screen.add(the_ship)

        games.mouse.is_visible = False

        games.screen.event_grab = True

    def play(self):

        start = games.screen.width - 55
        for i in range(2):
            the_alien = Alien(self, x = start, y=55)
            games.screen.add(the_alien)
            if i % 2 == 0:
                start = 55
            else:
                start = games.screen.width - 55

        games.screen.mainloop()


    def update_score(self):
        self.score.value += 10 

    def next_level(self):
        #display message for next level
        self.level += 1
        self.level_display.value += 1

        if self.level == 2:
            self.speed = 4
        elif self.level == 3:
            self.speed = 6
        #elif self.level == 4:
        #    self.speed = 8
        #elif self.level == 5:
        #    self.speed = 10
        
        start = games.screen.width - 55
        for i in range(2):
            the_alien = Alien(self, x = start, y=55, speed = self.speed)
            games.screen.add(the_alien)
            if i % 2 == 0:
                start = 55
            else:
                start = games.screen.width - 55

    def set_winner(self, winner):
        self.winner = winner

        if self.winner == "Alien":
            message = "Game Over - You Lose Sucker!"
            self.show_message(message)
        elif self.winner == "Player":
            message = "Game Over - You Are A Winner Baby!"
            self.show_message(message)
            
     
    def show_message(self, message):

        self.message = message
        
        game_message = games.Message(value = self.message,
                                      size = 40,
                                      color = color.yellow,
                                      x = games.screen.width/2,
                                      y = games.screen.width/10,
                                      lifetime = 3 * games.screen.fps,
                                      is_collideable = False)
        games.screen.add(game_message)

    

def main():
    game = Game()
    game.play()

# start it up!
main()

