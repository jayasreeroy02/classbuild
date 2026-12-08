class Engine():
    def start(self):
        print("Engine started")
    def stop(self):
        print("Engine stopped")
class car():
    def __init__(self):
        print("....")
        self.Engine = Engine()
        print(".....")
c = car()
c.Engine.start()
