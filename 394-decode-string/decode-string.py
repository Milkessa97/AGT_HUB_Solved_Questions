class Solution:
    def decodeString(self, s: str) -> str:

        def dfs(i):
            result = []
            num = 0

            while i < len(s):
                c = s[i]

                if c.isdigit():
                    num = num * 10 + int(c)

                elif c == '[':
                    sub, i = dfs(i + 1)
                    result.append(sub * num)
                    num = 0
                    continue

                elif c == ']':
                    return ''.join(result), i + 1

                else:
                    result.append(c)

                i += 1

            return ''.join(result), i

        return dfs(0)[0]