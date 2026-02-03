class SoccerAgent:
    def __init__(self):
        self.has_ball = False

 
    def sense_environment(self, ball_distance, goal_distance):
        self.ball_distance = ball_distance
        self.goal_distance = goal_distance

  
    def move_to_ball(self):
        print("Agent is moving towards the ball...")

    def shoot_goal(self):
        print("Agent shoots the ball towards the goal! ⚽🥅")

    def pass_ball(self):
        print("Agent passes the ball to a teammate.")

    def decide_action(self):
        if not self.has_ball:
            self.move_to_ball()
            self.has_ball = True
            print("Agent gained possession of the ball.")
        else:
            if self.goal_distance < 10:
                self.shoot_goal()
            else:
                self.pass_ball()
                
agent = SoccerAgent()

print("---- Soccer PEAS Agent Simulation ----")
agent.sense_environment(ball_distance=5, goal_distance=8)
agent.decide_action()
agent.decide_action()