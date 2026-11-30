class MyQueue(object):

    def __init__(self):
        self.input_stack = []
        self.output_stack = []

    def push(self, x):
        # While outputStack is not empty, pop elements from outputStack and push them to inputStack
        while self.output_stack:
            self.input_stack.append(self.output_stack.pop())

        # Push the new element (x) onto inputStack
        self.input_stack.append(x)

        # While inputStack is not empty, pop elements from inputStack and push them to outputStack
        while self.input_stack:
            self.output_stack.append(self.input_stack.pop())

    def pop(self):
        return self.output_stack.pop()

    def peek(self):
        return self.output_stack[-1]

    def empty(self):
        return not bool(self.output_stack)