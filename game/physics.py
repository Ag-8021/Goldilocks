from config import DT, PLAYER_W, RUN_SPEED, GRAVITY, JUMP_V, GROUND_EPS

class Player:
    #x is left edge and y=ht above ground (up is +ve)

    def __init__(self,x=0.0):
        self.x=x
        self.y=0.0
        self.vy=0.0
        self.grounded=True
        self.alive=True

    def supported(self,gaps):
        #gaps is the list of gaps in the format [(start,end),(start 2 , end 2)...]
        left=self.x
        right=self.x+PLAYER_W

        for gs,ge in gaps:
            if (left>=gs) and (right<=ge):
                return False
        return True

    def step(self,move,jump,gaps):
        #Goes to next frame , move in {-1,0,1}

        if not self.alive:
            return

        self.x +=move*RUN_SPEED*DT

        if self.grounded and jump:
            self.vy= JUMP_V
            self.grounded=False

        if self.grounded:
            if not self.supported(gaps):
                self.grounded=False
            return

        self.y+= self.vy*DT - 0.5*GRAVITY*(DT**2)

        self.vy-=GRAVITY*DT

        if (self.y <= GROUND_EPS) and (self.vy <0):
            if self.supported(gaps):
                self.y=0.0
                self.vy=0.0
                self.grounded=True

            else:
                self.alive=False