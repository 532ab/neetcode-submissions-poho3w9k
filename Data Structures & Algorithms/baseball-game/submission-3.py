class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        
        for i in range(len(operations)):
            if operations[i] == '+':
                tmp = stack[-1] + stack[-2]
                stack.append(tmp)
            elif operations[i] == 'C':
                stack.pop()
            elif operations[i] == 'D':
                tmp = stack[-1] * 2
                stack.append(tmp)
            else:
                stack.append(int(operations[i]))
        
        return sum(stack)
