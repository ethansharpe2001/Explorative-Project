
class TuringMachine(tapesize=100000):
    def __init__(self):
        self.tape = [self.tapesize] * '$'
        self.head = 0
    
    def Right(self):
        # legnth of tape is the size - 1 (for index). Max head is size - 1.
        if (self.tape.length() - 1 > self.head + 1):
    
