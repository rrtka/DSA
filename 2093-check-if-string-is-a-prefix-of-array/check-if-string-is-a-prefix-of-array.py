class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ns=""
        for i in words:
            ns+=i
            if ns==s:
                return True
        return False