class Solution:
    def isValid(self, s: str) -> bool:
        D={')':'(','}':'{',']':'['}
        stack=[]
        for i in s:
            if i not in D:
                stack.append(i)
            else:
             if not stack:
                 return False
             else:
                 popped=stack.pop()
                 if popped != D[i]:
                  return False
        return not stack