class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = "".join(char for char in s if char.isalnum()).lower()
        reversedStr = result[::-1]
       
        if result == reversedStr:
            return True

        else:
            return False