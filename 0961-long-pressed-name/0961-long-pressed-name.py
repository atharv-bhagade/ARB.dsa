class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        name += "?"
        typed += "?"
        x = len(name)
        y = len(typed)

        i = 0 
        j = 0 
        count_x = 0
        count_y = 0
        while (i < x-1 and j < y-1):
            while (name[i] == name[i+1]):
                i += 1
                count_x += 1 
            while (typed[j] == typed[j+1]):
                j += 1
                count_y += 1 
            if (name[i] != typed[j]  or count_x > count_y):
                return False
            else:
                count_x = 0
                count_y = 0 
                i += 1
                j += 1

        return (name[i] == "?" and typed[j] == "?")
            
        