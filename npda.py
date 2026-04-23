
class NPDA:
    def __init__(self, state_table, initial_state, initial_tape):
        self.tape= list(initial_tape)
        self.table = state_table
        self.state = initial_state
        self.stack= [] #created empty stack and took out the head location (using head var instead)
    
    def begin(self):
        stack= [(0, self.state,[])] #initializing stack instead of queue
        while stack: #while stack not empty
            head, state, stacking= stack.pop() #pops last stack value unlike queue (pops first)
            if head < len(self.tape): #reading symbol if not at the end
                symbol= self.tape[head]
            else:
                symbol= "e" #e transitions can exist at the end of the tape initially gave me a bug
            if (state, "e") in self.table:
                for pop, push, new_state in self.table[(state, "e")]: #e transitions
                    new_stack= stacking.copy() #copy stack per instruction
                    if pop != "e": #pop not e
                        if not new_stack or new_stack[-1] != pop: 
                            continue #skip 
                        new_stack.pop() #popping
                    if push != "e": #push not e
                        new_stack.append(push) #pushing
                    stack.append((head, new_state, new_stack)) #append to stack
            if (state, symbol) in self.table: #repeating same process but with symbol instead of e
                for pop, push, new_state in self.table[(state, symbol)]: #symbol transitions
                    new_stack= stacking.copy()
                    if pop != "e":
                        if not new_stack or new_stack[-1]!= pop:
                            continue
                        new_stack.pop()
                    if push != "e": 
                        new_stack.append(push)
                    stack.append((head+1, new_state, new_stack)) #unlike e case here we move head forward bc we read the symbol
            if head==len(self.tape) and state in self.table["ACCEPTS"]:#if head is at end of tape and state is accept
                print("The machine ACCEPTS your input!")
                return "ACCEPT"
        # the table does not have an appropriate instruction
        print("The machine REJECTS your input!")
        return "REJECT"
    
def read_table(filename):
    with open(filename, "r") as f:
        lines = f.read().strip().split("\n")
    state_table = {}
    state_table["ACCEPTS"]= set(lines[0].split())#like an accept lookup table
    for line in lines[1:]:#starting from 1
        l = line.split()
        key= (l[0], l[1]) 
        val = (l[2], l[3], l[4])
        if key not in state_table:#making sure to initialize key
            state_table[key]= []
            # print(f"key {key} w {val}")
        state_table[key].append(val)
    return state_table

def read_tests(filename):
    with open(filename, "r") as f:
        lines = f.read().strip().split("\n")
    tapes = []
    for line in lines:
        l = line.split()
        tapes.append((l[0], l[1]))
    return tapes
                        
def main():
    filename = input("Enter the name of the input file: ") or "e2.txt"
    state_table = read_table(filename)
    tapes = read_tests(filename[:filename.index(".")] + "-tests.txt")
    for tape in tapes:
        initial_state = "1" #now starts from q1 instead of 0
        T = NPDA(state_table, initial_state, tape[0])
        result = T.begin()
        if result == tape[1]:
            print(f"tape {tape} test successful")
        else:
            print(f"tape {tape} test UNSUCCESSFUL")
main()
