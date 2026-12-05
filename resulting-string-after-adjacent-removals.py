class Solution:
    def resultingString(self, s: str) -> str:
        # Stabilized coarse grid (the wake behind the moving front)
        wake: list[str] = []
        
        for ch in s:
            if wake:
                # Cyclic distance on Z / 26Z between incoming site and wake boundary
                diff = abs(ord(ch) - ord(wake[-1]))
                if diff == 1 or diff == 25:
                    # Adaptive restriction: local annihilation contracts the grid
                    wake.pop()
                    continue
            
            # Site is locally stable; append to the equilibrium wake
            wake.append(ch)
            
        return "".join(wake)        
