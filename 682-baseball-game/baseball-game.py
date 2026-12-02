class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        totalResult = 0
        for i in range(len(operations)):
            if operations[i] != "C" and operations[i] != "D" and operations[i] != "+":
                stack.append(int(operations[i]))
            elif operations[i] == "C":
                if len(stack) > 0:
                    stack.pop()
            elif operations[i] == "D":
                if len(stack) > 0:
                    stack.append(stack[-1] * 2)
            else:
                if len(stack) > 0:
                    prevFirstScore = stack[-1]
                    stack.pop()
                    if len(stack) > 0:
                        prevSecondScore = stack[-1]
                        stack.append(prevFirstScore)
                        stack.append(prevFirstScore + prevSecondScore)
                    else:
                        stack.append(prevFirstScore)
        while len(stack) > 0:
            totalResult += stack[-1]
            stack.pop()
        return totalResult