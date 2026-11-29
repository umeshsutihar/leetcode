class Solution:
    def minMoves(self, n: int, maxDoubles: int) -> int:
        #In this problem, rather than going from 1 till target, go from target to 1. 

        #Because to save most of the steps, we want to take big jumps, right? 
        #      Because 2 into 2 will be 4, and 4 into 2 will be 8, 8 into 2 will be 16, right? 

        # But we don't know when to take jumps. Let's say our answer is still 14 only, and right now we were at 8.
        #         We multiply it by 2, and we reach 16, kind of shit, so that will require some heavy things. 

        #So that's why we moved from target to one, like backwards. 
#-----------------------------------------------------------------------------------------------------------------------

        #---------------------------------------------------------------------------------------------
        """
        example2
        if n==19 

        maxDouble =2
                    D                   D
        19--->18----------------->9-->8-------->4-->3-->2-->1    7 arrows 7 steps ans is 7 

        #---------------------------------------------------------------------------------------------
        note for the odd elements, we cannot divide it by 2. 
        For an odd element like 19, we first have to convert it to an 18 by one step of -=1

        Then only we can divide an even number 18 by 2 to get a big leap. 
        """
        #---------------------------------------------------------------------------------------------

    #-----------------------------------------------------------------------------------------------------------------------
        moves = 0 

        while n>1:
            if n%2==1:
                n-=1
                moves+=1
            else: #n is even
                if maxDoubles>0: #use divide by 2
                    n//=2
                    maxDoubles-=1
                    moves+=1
                else:
                    break
        

        #for the remainings it will be done using -1 -1 irrespect of odd left or even left cause we already ran out of maxDOubels presses
        if n>1:
            moves += n-1
        return moves

 

