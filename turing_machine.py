
class TuringMachine(tapesize=100000):
    def __init__(self):
        self.tape = [self.tapesize] * '$'
        self.head = 0
    
    def R(self): #Right Move
        # legnth of tape is the size - 1 (for index). Max head is size - 1.
        # since we decremend tape length, and inc head. Then remove -1 lhs, + 1 rhs
        if (len(self.tape) > self.head):
            raise "Tape Memory Exceeded on RHS"
        else:
            self.head += 1

    def L(self): #Left Move
        if (self.head == 0):
            raise "Tape Memory Exceeded on LHS"
        else:
            self.head -= 1
