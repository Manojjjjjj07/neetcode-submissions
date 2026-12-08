class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+","-","*","/"}

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                first = stack.pop()
                second = stack.pop()

                if token=="+":
                    result = second + first
                elif token=="-":
                    result = second - first
                elif token=="*":
                    result = second * first
                else:
                    result = abs(second) // abs(first)
                    if (first<0) != (second<0):
                        result = -result
                
                stack.append(result)
        return stack[-1]