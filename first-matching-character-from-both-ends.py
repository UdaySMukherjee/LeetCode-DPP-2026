class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        #print(f"Value of s {s}")
        l = len(s)

        if l % 2 == 1:
            scan_length = len(s) // 2
        else:
            scan_length = len(s) // 2 - 1

        #print(f"Value of scan_length {scan_length}")

        for i in range(0, scan_length + 1):
            #print(f"Value of i {i}")
            other_i = l - 1 - i
            #print(f"Value of other_id {other_i}")
            if s[i] == s[other_i]:
                return i

        return -1


        
